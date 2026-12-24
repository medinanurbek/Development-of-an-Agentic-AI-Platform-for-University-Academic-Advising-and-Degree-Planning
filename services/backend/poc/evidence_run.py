"""Write a fresh trace without overwriting the submitted run."""
from pathlib import Path
from fastapi.testclient import TestClient
import hashlib
import json
import platform
from main import app
from adviser import EXAMPLES, MODEL
from start import RUNTIME, MODEL as SHA

EXPECTED = {'gpa':'GPA','english':'GPA','russian':'GPA','both':'BOTH','both_ru':'BOTH',
            'plan':'PLAN','other':'OTHER'}


def run():
    rows=[]
    with TestClient(app) as api:
        for k,label in EXPECTED.items():
            x=api.post('/advice',json={'example':k}).json()
            rows.append(dict(example=k,question=EXAMPLES[k],expected=label,match=x['route']==label,result=x))
        extra=[]
        for k,f,fail in [('english','missing','none'),('both','P08','gpa'),('both','P08','model'),
                         ('plan','P02','none'),('plan','P27','none'),('plan','P30','none')]:
            data=dict(example=k,fixture=f,fault=fail)
            extra.append(dict(request=data,result=api.post('/advice',json=data).json()))
        direct=[api.post(path,json={'fixture':'P08'}).json() for path in ['/calculations','/plans/check']]
    n=sum(r['match'] for r in rows)
    report=dict(model=MODEL,weights=SHA,runtime='llama.cpp b13683',runtime_zip=RUNTIME,
                python=platform.python_version(),platform=platform.system(),matched=n,
                hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in Path('.').glob('*.py')},
                probes=rows,additional=extra,direct=direct)
    Path('latest.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
    print(n,'of',len(rows),'route labels matched. See latest.json')
    x=next(r['result'] for r in rows if r['example']=='both')
    assert [c['tool'] for c in x['calls']]==['gpa','plan']
    assert all(c['revision']=='r1' for c in x['calls'])
    assert [c['output'] for c in x['calls']]==direct
    assert direct[0]['gpa']=='2.33' and direct[1]['violations']==['T1 E: requires B']
    assert [r['result']['status'] for r in extra]==['clarify','partial','model_unavailable','completed','clarify','completed']
    assert extra[0]['result']['calls'][0]['output']==dict(status='clarify',field='credits',course='X')
    assert extra[1]['result']['calls'][0]['output']=={'status':'tool_error'}
    assert extra[1]['result']['calls'][1]['output']==direct[1]
    assert not extra[2]['result']['calls']
    assert [r['result']['calls'][0]['output']['status'] for r in extra[3:]]==['valid','unresolved','invalid']
    print('Core scenario assertions passed.')

