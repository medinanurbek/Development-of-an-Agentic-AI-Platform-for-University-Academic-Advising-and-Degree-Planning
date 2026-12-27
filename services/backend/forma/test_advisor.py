import unittest
from unittest.mock import patch

from advisor import advise, redact


def choose(system,text,choices):
    return 'other' if 'other' in choices else choices[0]


class Advice(unittest.TestCase):
    def setUp(self):
        self.state=dict(rev=2,grades=[['A',1,5,4],['B',1,10,3],['C',2,5,0],['D',2,10,2]])

    def test_review(self):
        r=advise('Проанализируй мою успеваемость, остаток кредитов и план. На чём сосредоточиться?',self.state,None,choose)
        self.assertEqual([t['tool'] for t in r['trace']],['grades','degree','schedule'])
        self.assertIn('2.33',r['answer'])
        self.assertIn('пока нет',r['answer'])
        self.assertEqual(r['revision'],2)

    def test_stale(self):
        result=advise('Check GPA and plan',self.state,dict(rev=1),choose)
        self.assertIn('outdated',result['answer'])
        self.assertEqual(len(result['trace']),2)

    def test_no_guess(self):
        self.state['grades'][1][2]=None
        r=advise('Какой GPA?',self.state,None,choose)
        self.assertIn('кредиты',r['answer'])
        self.assertNotIn('2.33',r['answer'])

    def test_followup(self):
        r=advise('Могу ли я достичь GPA 3.00?',self.state,None,choose)
        self.assertIn('Укажи',r['answer'])
        r=advise('А если за 15 кредитов?',self.state,None,choose,previous=r)
        self.assertIn('2.89',r['answer'])
        self.assertIn('недостижима',r['answer'])

    def test_tool_failure(self):
        with patch('advisor.totals',side_effect=RuntimeError('private marker')):
            r=advise('My GPA and plan',self.state,None,choose)
        self.assertEqual([t['status'] for t in r['trace']],['failed','ok'])
        self.assertNotIn('2.33',r['answer'])
        self.assertNotIn('private marker',str(r))

    def test_model_outage(self):
        def offline(*args):
            raise TimeoutError
        r=advise('GPA',self.state,None,offline)
        self.assertEqual(r['mode'],'fallback')
        self.assertIn('2.33',r['answer'])

    def test_private_input(self):
        sent=[]
        def capture(system,text,choices):
            sent.append(text)
            return choose(system,text,choices)
        ask=redact('Review my progress student@example.org nickname secret=secretvalue session sid123',['nickname'])
        advise(ask,self.state,None,capture)
        for marker in ['example.org','nickname','secretvalue','sid123']:
            self.assertNotIn(marker,str(sent))

