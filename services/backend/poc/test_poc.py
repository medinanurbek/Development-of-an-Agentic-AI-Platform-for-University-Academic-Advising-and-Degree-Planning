import unittest
from dataclasses import replace
from unittest.mock import patch
from fastapi.testclient import TestClient
import adviser as a
from main import app

api = TestClient(app)


class Checks(unittest.TestCase):
    def ask(self, route='BOTH', example='both', **kwargs):
        return a.advise(a.EXAMPLES[example], router=lambda _: route, **kwargs)

    def test_weighted_including_zero(self):
        x = a.gpa(a.BASE)
        self.assertEqual((x['points'], x['credits'], x['gpa']), (70, 30, '2.33'))

    def test_round_once(self):
        self.assertEqual(a.gpa(replace(a.BASE, attempts=(('A',1,1),('B',7,2))))['gpa'],'1.88')

    def test_missing(self):
        self.assertEqual(a.gpa(a.FIXTURES['missing']),dict(status='clarify',course='X',field='credits'))

    def test_limits(self):
        for w,g in [(0,1),(1,5),(1,-1)]:
            self.assertEqual(a.gpa(replace(a.BASE, attempts=(('A',w,g),)))['status'],'invalid_input')

    def test_empty(self):
        self.assertEqual(a.gpa(replace(a.BASE, attempts=()))['status'],'clarify')

    def test_plans(self):
        for k,status in [('P02','valid'),('P08','invalid'),('P27','unresolved'),('P30','invalid')]:
            with self.subTest(k=k):
                x = a.plan(a.FIXTURES[k])
                self.assertEqual(x['status'],status)
                self.assertEqual(bool(x['unknowns']),k in ('P27','P30'))

    def test_concurrent_not_prior(self):
        self.assertIn('T1 E: requires B',a.plan(replace(a.BASE,terms=(('B','E'),)))['violations'])

    def test_limit_and_duplicate(self):
        errors=a.plan(replace(a.BASE,terms=(('B','B','C'),)))['violations']
        self.assertEqual(errors,['T1: more than 10 credits','T1 B: duplicate enrolment'])

    def test_both(self):
        x=self.ask()
        self.assertEqual([(t['tool'],t['revision']) for t in x['calls']],[('gpa','r1'),('plan','r1')])
        self.assertEqual(x['calls'][1]['output']['violations'],['T1 E: requires B'])

    def test_bad_label(self):
        self.assertEqual(self.ask('DELETE')['status'],'route_rejected')

    def test_veto(self):
        self.assertEqual(self.ask('GPA')['calls'],[])

    def test_unsupported(self):
        self.assertEqual(self.ask('OTHER','other')['status'],'unsupported')

    def test_model_down(self):
        self.assertEqual(self.ask(fault='model')['calls'],[])

    def test_partial(self):
        x=self.ask(fault='gpa')
        self.assertEqual(x['status'],'partial')
        self.assertEqual(x['calls'][0]['output'],{'status':'tool_error'})
        self.assertEqual(x['calls'][1]['output']['status'],'invalid')

    def test_failure(self):
        self.assertEqual(self.ask('PLAN','plan',fault='plan')['status'],'failed')

    def test_direct(self):
        with patch('adviser.httpx.post',side_effect=AssertionError):
            self.assertEqual(api.post('/calculations',json={}).json()['gpa'],'2.33')
            self.assertEqual(api.post('/plans/check',json={'fixture':'P02'}).json()['status'],'valid')

    def test_input_contract(self):
        for data in [{'example':'both','file':'x'},{'example':'other','fixture':'unknown'},{'example':'custom'}]:
            self.assertEqual(api.post('/advice',json=data).status_code,422)

    def test_timeout(self):
        with patch('adviser.httpx.post',side_effect=TimeoutError):
            self.assertEqual(api.post('/advice',json={'example':'both'}).json()['status'],'model_unavailable')

    def test_no_academic_fields(self):
        with patch('adviser.httpx.post') as post:
            post.return_value.json.return_value={'choices':[{'message':{'content':'BOTH'}}]}
            api.post('/advice',json={'example':'both'})
            payload=post.call_args.kwargs['json']
            self.assertEqual([m['content'] for m in payload['messages']],[a.SYSTEM,a.EXAMPLES['both']])

    def test_ui(self):
        self.assertEqual(api.get('/').status_code,200)
        self.assertEqual(set(api.get('/catalog').json()['questions']),set(a.EXAMPLES))

