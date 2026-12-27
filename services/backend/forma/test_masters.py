"""Local catalogue and admissions checks with a fixed application cycle."""
import unittest
from datetime import datetime
from pydantic import ValidationError

from masters import Preferences, catalogue, recommend
from advisor import route, advise


def guide(grades=None, date="2026-12-27T10:00:00+05:00", **kwargs):
    return catalogue({"grades":grades or [],"rev":1},Preferences(**kwargs).model_dump(),
                     datetime.fromisoformat(date))


def card(result, key):
    return next(c for c in result["cards"] if c["id"]==key)


class Applications(unittest.TestCase):
    def test_missing_values(self):
        report=guide()
        self.assertIsNone(report["gpa"])
        self.assertEqual(len(report["cards"]),7)
        for c in report["cards"]:
            self.assertTrue(all(k["status"]=="Unknown" for k in c["checks"]))
            self.assertTrue(c["links"])
            self.assertFalse(c["evidence"])
        self.assertEqual(card(report,"nu-cs")["phase"],"TBA")
        self.assertEqual(card(report,"aitu-ai")["phase"],"Annual window")

    def test_grade_evidence_and_ielts(self):
        report=guide([["TR1",1,5,3.33,"Probability and Statistics"],
                      ["TR2",2,5,0,"Linear Algebra"]],focus="data",overall=6.5,writing=5.5)
        c=card(report,"nu-ds")
        self.assertEqual([x["name"] for x in c["evidence"]],["Probability and Statistics"])
        self.assertEqual([x["status"] for x in c["checks"]],
                         ["Below","Met","Below","Unknown","Unknown","Unknown"])
        self.assertEqual(report["cards"][0]["id"],"aitu-data")
        c=card(guide([["Linear Algebra",1,5,2.5]],overall=6,writing=6,
                     listening=5.5,reading=5.5,speaking=5.5),"nu-ds")
        self.assertTrue(all(x["status"]=="Met" for x in c["checks"]))

    def test_ct_sections_and_grant(self):
        c=card(guide(language=25,first=7,second=36,readiness=7),"aitu-ai")
        self.assertEqual(c["checks"][0]["value"],75)
        self.assertIn("thresholds met",c["funding_note"])
        self.assertEqual(card(guide(ct=85,first=6),"aitu-ai")["below"],1)
        for vals in [dict(ct=92,language=24,first=18,second=20,readiness=12),
                     dict(ct=148,language=1),dict(readiness=31),dict(overall=6.3),
                     dict(saved=["unknown"]),dict(done={"nu-ds":[99]})]:
            with self.assertRaises(ValidationError):
                guide(**vals)

    def test_deadlines_and_awards(self):
        for date,phase in [("2026-12-01T01:00:00+00:00","Upcoming"),
                           ("2027-01-06T02:59:00+05:00","Open"),
                           ("2027-01-06T03:00:00+05:00","Closed")]:
            c=card(guide(date=date),"aalto-cs")
            self.assertEqual(c["phase"],phase)
        report=guide(aalto_fee="exempt",nu_route="international")
        self.assertIn("cannot apply",card(report,"aalto-cs")["funding_note"])
        self.assertIn("Abay",card(report,"nu-cs")["funding_note"])

    def test_follow_up_uses_selected_programme_and_progress(self):
        state={"rev":1,"grades":[]}
        report=guide(done={"nu-ds":[0]})
        def ask(question,previous=None):
            return advise(question,state,None,lambda *_:"other",previous,report)
        first=ask("Магистратура NU MSc in Data Science")
        self.assertEqual(first["actions"][0]["slot"],"nu-ds")
        reply=ask("А какие документы?",dict(first,mastersVersion=2))
        self.assertEqual([a["slot"] for a in reply["actions"]],["nu-ds"])
        self.assertIn("Сертификат по английскому",reply["answer"])
        self.assertNotIn("Официальный транскрипт",reply["answer"])

    def test_advisor_selection(self):
        report=guide(country="Finland")
        text,picks=recommend("Which master's programmes?",report,False)
        self.assertEqual([c["school"] for c in picks],["Aalto"])
        text,picks=recommend("Какие гранты на магистратуре 7M06103?",report,True)
        self.assertEqual([c["id"] for c in picks],["aitu-data"])
        self.assertIn("КТ",text)
        text,picks=recommend("Compare master's programmes in data science",guide(),False)
        self.assertEqual({c["id"] for c in picks},{"aitu-data","nu-ds"})
        self.assertEqual(route("Как сохранить грант бакалавриата?", "other"),["policy"])
        self.assertEqual(route("Какие гранты для магистратуры NU?", "other"),["masters"])
