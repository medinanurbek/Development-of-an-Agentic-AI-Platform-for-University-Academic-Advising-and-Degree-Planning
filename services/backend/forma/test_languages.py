import unittest
from advisor import advise
from languages import LABELS, PLAN, kk
from masters import SCHOOLS, Preferences, catalogue


class Languages(unittest.TestCase):
    def test_catalogue_coverage(self):
        for slot in PLAN["requirements"]:
            for title in slot["choices"]:
                self.assertIn(title,LABELS)
        for school in SCHOOLS.values():
            for message in [*school["documents"],school["funding"],school["requirements"]]:
                for part in message.split(" · "):
                    if part not in {"SCAI","M094","Aalto Excellence Scholarship"}:
                        self.assertIn(part,LABELS)
        self.assertIn("BD-3",kk("Requires an earlier pass in BD-3"))

    def test_advisor(self):
        state={"grades":[["A",1,5,3],["B",2,5,4]],"rev":2}
        def ask(q,lang):
            return advise(q,state,None,lambda *_:"other",language=lang)
        for language,word in [("kk","бағаланған"),("ru","оценками"),("en","graded")]:
            answer=ask("GPA",language)["answer"]
            self.assertIn("3.50",answer)
            self.assertIn(word,answer)
        self.assertIn("қалды",ask("Оқуды бітіру үшін не қалды?", "kk")["answer"])
        self.assertIn("жоспар жоқ",ask("Жоспарымда қайшылық бар ма?","kk")["answer"])
        self.assertIn("Дене шынықтыру",ask("Оқуды аяқтау", "kk")["answer"])

    def test_programme_details(self):
        state={"grades":[],"rev":1}
        report=catalogue(state,Preferences(nu_route="domestic",writing=5.5).model_dump())
        result=advise("NU MSc in Data Science магистратурасының талаптары қандай?",
                      state,None,lambda *_:"other",report=report,language="kk")
        for value in ("Жазылым 5.5","Келесі қадам","NU білім грантын","Ресми транскрипт"):
            self.assertIn(value,result["answer"])
        self.assertEqual(result["actions"][0]["slot"],"nu-ds")
