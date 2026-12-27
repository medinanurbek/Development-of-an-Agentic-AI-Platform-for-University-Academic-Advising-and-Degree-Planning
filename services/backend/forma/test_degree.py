import unittest

from degree import PLAN, audit


class DegreeTests(unittest.TestCase):
    def reference(self, passed, extra=()):
        plan = dict(PLAN, target=20, requirements=[
            dict(id=x,code=x,credits=5,choices=[x]) for x in "ABC"
        ]+[dict(id="G",code="E / F",choices=["E","F"],credits=5)])
        return audit([[code,i+1,5,3] for i,code in enumerate(passed)]+list(extra),1,plan)

    def test_d01(self):
        self.assertEqual(self.reference("ABCE")["left"],0)

    def test_d02(self):
        result=self.reference("AEF",[["B",1,5,0],["C",2,5,None]])
        self.assertEqual(result["groups"]["Electives"]["left"],0)
        self.assertEqual(result["left"],10)
        self.assertEqual([(s["id"],s["status"]) for s in result["slots"] if s["status"]!="Completed"],
                         [("B","Not passed"),("C","In progress")])

    def test_d03(self):
        result=self.reference("AABC")
        self.assertEqual(result["groups"]["Core"]["earned"],15)
        self.assertEqual(result["groups"]["Electives"]["left"],5)

    def test_d04(self):
        result=self.reference("ABCZ")
        self.assertEqual(result["review"][0]["title"],"Z")
        self.assertEqual(result["left"],5)

    def test_catalogue(self):
        rows=[]
        for i,item in enumerate(PLAN["requirements"]):
            rows.append([str(i),i%12+1,item["credits"],3,item["choices"][0],82,"B"])
        result=audit(rows,3)
        self.assertEqual((result["earned"],result["unlisted"],result["left"]),(240,0,0))
        self.assertEqual(result["groups"]["Electives"]["total"],44)
        self.assertEqual(audit(rows[:-1],1)["left"],8)

    def test_repeated_subjects(self):
        rows=[["TR"+str(i),i,2,2,"Physical Education",65,"C"] for i in range(1,5)]
        rows.extend([["T5",5,4,3,"Industrial Practice",80,"B"],
                     ["T6",6,5,3,"Industrial Practice",80,"B"],
                     ["T7",7,5,3,"Kazakh Language 1",80,"B"]])
        result=audit(rows,1)
        self.assertEqual(result["earned"],17)
        self.assertEqual(result["review"][0]["reason"],"Credit mismatch")
        self.assertEqual(next(r["status"] for r in result["slots"] if r["id"]=="MD-9"),"Missing")

