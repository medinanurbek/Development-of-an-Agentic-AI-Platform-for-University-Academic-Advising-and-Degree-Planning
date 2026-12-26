"""PA2 AT-10 references and scheduling regressions."""
import unittest
from planner import validate, solve, build, RequestPlan
from degree import audit


class Acceptance(unittest.TestCase):
    def check(self, n, text, expected=()):
        done={6:set(),7:set(),12:{'B'}}.get(n,{'A'})
        caps={1:None if n==29 else 10,2:4 if n==16 else 10}
        courses={k:dict(offered=[1,2],needs=[],credits=5) for k in 'BCDEFJ'}
        courses['C']['needs']=[['A','B']]
        courses['D']['needs']=[['C']]
        courses['E']['needs']=[['A'],['B']]
        courses['E']['group']=courses['F']['group']='G'
        courses['J']['group']='H'
        if n==15:
            courses['C']['credits']=6
        if n==25:
            courses['E']['concurrent']=['B']
        if n==28:
            courses['C']['conflict']=True
        for k in {17:'B',18:'D',19:'E',20:'BC',27:'B',30:'E'}.get(n,''):
            courses[k]['offered']=None if n>=27 else [1] if n in (18,19) else [2]
        terms={j:list(keys) for j,keys in enumerate(text.split(),1)}
        errors=validate(terms,courses,done,caps,{'H'})
        actual=[(e['term'],e['id'],e['reason'],e['unknown']) for e in errors]
        self.assertEqual(actual,list(expected),f'P{n:02}')

    def test_p01_to_p30(self):
        req='Requires an earlier pass in '
        load='15 credits exceed the 10-credit limit'
        unavailable='Not offered this trimester'
        elective='Only one selection in G'
        unknown='Offering calendar unknown'
        for n,text in enumerate(['C','BC DE','B E','C D','F','B C'],1):
            self.check(n,text)
        self.check(7,'C',[(1,'C',req+'A or B',False)])
        self.check(8,'CE BD',[(1,'E',req+'B',False)])
        self.check(9,'BE',[(1,'E',req+'B',False)])
        self.check(10,'CD',[(1,'D',req+'C',False)])
        self.check(11,'D',[(1,'D',req+'C',False)])
        self.check(12,'E',[(1,'E',req+'A',False)])
        self.check(13,'BCF',[(1,'',load,False)])
        self.check(14,'B CEF',[(2,'',load,False),(2,'F',elective,False)])
        self.check(15,'BC',[(1,'','11 credits exceed the 10-credit limit',False)])
        self.check(16,'B E',[(2,'','5 credits exceed the 4-credit limit',False)])
        self.check(17,'B',[(1,'B',unavailable,False)])
        self.check(18,'C D',[(2,'D',unavailable,False)])
        self.check(19,'B E',[(2,'E',unavailable,False)])
        self.check(20,'BC',[(1,'B',unavailable,False),(1,'C',unavailable,False)])
        self.check(21,'B EF',[(2,'F',elective,False)])
        self.check(22,'FB E',[(2,'E',elective,False)])
        self.check(23,'J',[(1,'J','H closed to intake',False)])
        self.check(24,'B JE',[(2,'J','H closed to intake',False)])
        self.check(25,'BE')
        self.check(26,'C C',[(2,'C','Duplicate enrolment',False)])
        self.check(27,'B',[(1,'B',unknown,True)])
        self.check(28,'C',[(1,'C','Conflicting prerequisites',True)])
        self.check(29,'B',[(1,'','Credit limit unknown',True)])
        self.check(30,'E',[(1,'E',unknown,True),(1,'E',req+'B',False)])

    def test_recheck(self):
        course=dict(credits=5,needs=[['A','B']],offered=[1,2])
        def run(passed):
            return validate({1:['C']},{'C':course},passed,{1:10})
        previous=run({'A'})
        self.assertIn('A or B',run(set())[0]['reason'])
        course['offered']=[2]
        self.assertIn('Not offered',run({'A'})[0]['reason'])
        self.assertEqual(previous,[])

    def test_wait_and_dependency_chain(self):
        courses=dict(A=dict(credits=5,offered=[1],needs=[]),
                     B=dict(credits=5,offered=[1],needs=[['A']]),
                     C=dict(credits=5,offered=[2],needs=[['B']]))
        caps={t:10 for t in range(1,6)}
        plan,partial=solve(courses,set(),caps)
        self.assertFalse(partial)
        self.assertEqual(plan,dict(A=1,B=4,C=5))
        courses['A']['needs']=[['C']]
        self.assertEqual(solve(courses,set(),caps)[0],{})

    def test_narrow_offering(self):
        courses=dict(A=dict(credits=5,offered=[1,2],needs=[]),
                     B=dict(credits=5,offered=[1],needs=[]))
        self.assertEqual(solve(courses,set(),{1:5,2:5})[0],dict(A=2,B=1))

    def test_strict_unknown_and_manual(self):
        record=audit([],1)
        body=RequestPlan(version=1,start=1,caps=[10,None],rules={})
        result=build(record,body)
        self.assertEqual(len(result['blocked']),53)
        self.assertEqual(result['credits'],0)
        body.manual={'BD-1':2}
        self.assertEqual(len(build(record,body)['errors']),3)

