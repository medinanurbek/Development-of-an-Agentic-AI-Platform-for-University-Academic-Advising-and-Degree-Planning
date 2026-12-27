"""Integration checks against the running loopback app with disposable accounts."""
import secrets
import unittest

import httpx

from localdb import connect


class Accounts(unittest.TestCase):
    def setUp(self):
        self.a, self.b = self.client(), self.client()
        self.names = []
        self.addCleanup(self.remove_students)

    def client(self):
        client = httpx.Client(base_url="http://127.0.0.1:18785/api/",
                              headers={"X-Forma":"1"},trust_env=False)
        self.addCleanup(client.close)
        return client

    def remove_students(self):
        with connect() as db:
            for uid in self.names:
                db.execute("DELETE FROM students WHERE id=%s",(uid,))

    def register(self, client):
        credentials = dict(login="test_"+secrets.token_hex(5),password=secrets.token_hex(10))
        result = client.post("register",json=credentials)
        self.assertEqual(result.status_code,200)
        self.names.append(result.json()["id"])
        return result.json(),credentials

    def test_session(self):
        self.assertIn("uploadButton()",self.a.get("http://127.0.0.1:18785/").raise_for_status().text)
        self.assertEqual(self.a.get("me").status_code,401)
        user,credentials = self.register(self.a)
        self.assertEqual(self.b.post("register",json=credentials).status_code,409)
        token = self.a.cookies["forma_sid"]
        self.assertEqual(self.a.post("logout").status_code,200)
        self.assertEqual(self.b.get("me",headers={"Cookie":"forma_sid="+token}).status_code,401)
        self.assertEqual(self.a.post("login",json={**credentials,"password":"wrong"}).status_code,401)
        self.assertEqual(self.a.post("login",json=credentials).json()["id"],user["id"])
        self.assertEqual(self.a.post("logout",headers={"Origin":"https://example.org"}).status_code,403)

    def test_isolation_and_confirmation(self):
        user,credentials = self.register(self.a)
        other,_ = self.register(self.b)
        path = "students/"+user["id"]
        body = dict(version=1,state=user["state"])
        self.assertEqual(self.b.get(path+"/revisions").status_code,403)
        self.assertEqual(self.b.put(path,json=body).status_code,403)
        state = body["state"]
        state["grades"] = [["A",1,5,4]]
        self.assertEqual(self.a.put(path,json=body).status_code,422)
        state["grades"] = []
        state["draft"] = [["A",1,5,5]]
        self.assertEqual(self.a.put(path,json=body).status_code,422)
        state["draft"] = [["A",1,5,4]]
        self.assertEqual(self.a.put(path,json=body).status_code,200)
        self.assertEqual(self.a.put(path,json=body).status_code,409)
        body["version"]=2
        state.update(rev=2,grades=state["draft"],draft=None)
        self.assertEqual(self.a.put(path,json=body).status_code,200)
        self.a.post("logout")
        self.assertEqual(self.a.post("login",json=credentials).json()["state"],state)
        self.assertEqual(len(self.a.get(path+"/revisions").json()),2)
        self.assertEqual(self.b.get("me").json(),other)

    def test_planner_ownership_and_revision(self):
        student,credentials=self.register(self.a)
        other,_=self.register(self.b)
        path="students/"+student["id"]+"/plan"
        body=dict(version=1,start=1,caps=[10,10],rules={
            "BD-1":dict(offered=[1],needs=[]),
            "BD-10":dict(offered=[2],needs=[["BD-1"]])})
        self.assertEqual(self.b.post(path,json=body).status_code,403)
        result=self.a.post(path,json=body).raise_for_status().json()
        self.assertEqual(result["planner"]["placed"],{"BD-1":1,"BD-10":2})
        self.assertEqual(self.a.post(path,json=body).status_code,409)
        self.assertEqual(self.b.get("me").json(),other)
        self.a.post("logout")
        self.assertEqual(self.a.post("login",json=credentials).json()["planner"],result["planner"])

    def test_advisor_access(self):
        student,_=self.register(self.a)
        other,_=self.register(self.b)
        path="students/"+student["id"]+"/advisor"
        body=dict(version=1,question="Check my GPA and plan")
        self.assertEqual(self.b.post(path,json=body).status_code,403)
        self.assertEqual(self.a.post(path,json={**body,"version":2}).status_code,409)
        self.a.timeout=35
        reply=self.a.post(path,json=body).raise_for_status().json()[0]
        self.assertEqual(len(reply["trace"]),2)
        self.assertEqual(self.b.delete(path).status_code,403)
        self.assertEqual(self.b.get("me").json(),other)
        self.assertEqual(self.a.get("me").json()["conversation"],[reply])
        self.assertEqual(self.a.delete(path).json(),[])
        self.assertEqual(self.a.get("me").json(),student)

    def test_masters_profile_is_private_and_versioned(self):
        student,_=self.register(self.a)
        other,_=self.register(self.b)
        path="students/"+student["id"]+"/masters"
        prefs=dict(focus="data",saved=["nu-ds"],done={"nu-ds":[0]},writing=6.5)
        body=dict(version=student["version"],prefs=prefs)
        self.assertEqual(self.b.put(path,json=body).status_code,403)
        self.assertEqual(self.a.put(path,json=body).status_code,200)
        self.assertEqual(self.a.put(path,json=body).status_code,409)
        saved=self.a.get("me").json()["masters"]["prefs"]
        for k,v in prefs.items():
            self.assertEqual(saved[k],v)
        self.assertEqual(self.b.get("me").json(),other)

    def test_transcript(self):
        student,credentials = self.register(self.a)
        other,_ = self.register(self.b)
        path = "students/"+student["id"]+"/transcript/"
        text = ("1\tArt / Искусство\t2\t80\tB\t3\tGood\nTrimester 1 GPA - 3\n"
                "2\tArt / Искусство\t5\t95\tA\t4\tExcellent\nTrimester 2 GPA - 4")
        def preview(client, data):
            return client.post(path+"preview",headers={"X-Format":"tsv"},content=data.encode())
        self.assertEqual(preview(self.b,text).status_code,403)
        self.assertEqual(preview(self.a,"invalid").status_code,422)
        info = preview(self.a,text).json()
        self.assertEqual(self.a.get("me").json(),student)
        body = dict(version=student["version"],rows=info["rows"])
        self.assertEqual(self.b.post(path+"confirm",json=body).status_code,403)
        body["rows"][1]["term"]=1
        self.assertEqual(self.a.post(path+"confirm",json=body).status_code,422)
        body["rows"][1]["term"]=2
        saved=self.a.post(path+"confirm",json=body).json()
        self.assertEqual(saved["summary"]["gpa"],3.71)
        self.assertEqual(saved["summary"]["credits"],7)
        self.assertEqual(self.a.post(path+"confirm",json=body).status_code,409)
        self.a.post("logout")
        self.assertEqual(self.a.post("login",json=credentials).json(),saved)
        self.assertEqual(self.b.get("me").json(),other)


if __name__ == "__main__":
    unittest.main()

