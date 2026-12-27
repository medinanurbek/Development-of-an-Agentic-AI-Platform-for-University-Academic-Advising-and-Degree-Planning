"""NT-03 on a disposable database cluster. Never stop the student database."""
import os
from pathlib import Path
import secrets
import subprocess
import sys
import tempfile
import time

import httpx
import localdb

if len(sys.argv)>1 and sys.argv[1]=='serve':
    localdb.HOME=Path(sys.argv[2])
    localdb.DATA=localdb.HOME/'data'
    localdb.PORT=55439
    localdb.start()
    import uvicorn
    from app import app
    uvicorn.run(app,host="127.0.0.1",port=18786,log_level="error")
    sys.exit()


def check(step,root,credentials,expected=None):
    server=subprocess.Popen([sys.executable,__file__,"serve",root],stdout=subprocess.DEVNULL)
    try:
        with httpx.Client(base_url='http://127.0.0.1:18786/api/',trust_env=False,headers={'X-Forma':'1'}) as api:
            for _ in range(80):
                if server.poll() is not None:
                    raise RuntimeError("Cannot start isolated server")
                try:
                    if api.get('me').status_code==401:
                        break
                except httpx.ConnectError:
                    pass
                time.sleep(.2)
            else:
                raise TimeoutError("API unavailable")
            if step==1:
                record=api.post("register",json=credentials).raise_for_status().json()
                path="students/"+record["id"]
                s=record['state']
                s['draft']=[['A',1,5,4],['B',1,10,3],['C',2,5,0],['D',2,10,2]]
                api.put(path,json=dict(version=1,state=s)).raise_for_status()
                s.update(grades=s['draft'],draft=None,rev=2,base=[2,70,30],scenarios=[['X',10,4],['Y',10,3]])
                api.put(path,json=dict(version=2,state=s)).raise_for_status()
                result=api.get("me").raise_for_status().json()
                assert result["summary"]["gpa"]==2.33
            else:
                result=api.post("login",json=credentials).raise_for_status().json()
                for key in ['id','version','state','summary','audit']:
                    assert result[key]==expected[key],key
            api.post("logout").raise_for_status()
            return result
    finally:
        server.terminate()
        server.wait(timeout=10)
        if (root/'data'/'postmaster.pid').exists():
            subprocess.run([localdb.BIN/'pg_ctl.exe','-D',root/'data','-m','fast','-w','stop'],check=True,stdout=subprocess.DEVNULL)


if __name__=='__main__':
    import socket
    for port in (18786,55439):
        with socket.socket() as probe:
            probe.bind(('127.0.0.1',port))
    with tempfile.TemporaryDirectory(prefix="forma-nt03-") as directory:
        login=dict(login="fixture_"+secrets.token_hex(4),password=secrets.token_hex(12))
        root=Path(directory)
        first=check(1,root,login)
        second=check(2,root,login,first)
        print("NT-03 PASS | API and PostgreSQL restart | owner, version, workspace, summary and audit unchanged")
        print("Revision 2 | GPA 2.33 | X 10 x 4 | Y 10 x 3 |",second['audit']['version'])
