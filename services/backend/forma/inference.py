"""Private, loopback-only inference with a process-scoped credential."""
import atexit
import json
import secrets
import socket
import subprocess
import threading
import time
import httpx
from install_advisor import MODEL, BINARY, ROOT


class LocalModel:
    def __init__(self):
        self.proc=None
        self.lock=threading.Lock()
        self.url=None
        self.headers={}
        atexit.register(self.stop)

    def stop(self):
        if self.proc and self.proc.poll() is None:
            self.proc.terminate()
            self.proc.wait(timeout=5)

    def start(self):
        if self.proc and self.proc.poll() is None:
            return
        if not (BINARY.is_file() and MODEL.is_file()):
            raise RuntimeError("Install the local model")
        with socket.socket() as sock:
            sock.bind(('127.0.0.1',0))
            port=sock.getsockname()[1]
        self.url=f'http://127.0.0.1:{port}'
        token=secrets.token_urlsafe(32)
        self.headers={'Authorization':'Bearer '+token}
        path=ROOT/(secrets.token_hex(10)+'.key')
        path.write_text(token+'\n',encoding='ascii')
        try:
            self.proc=subprocess.Popen([BINARY,'-m',MODEL,'--host','127.0.0.1','--port',str(port),
                '--api-key-file',path,'--no-webui','--log-disable','-c','3072','-t','5','-np','1'],
                creationflags=subprocess.CREATE_NO_WINDOW,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
            with httpx.Client(trust_env=False,timeout=1) as client:
                for _ in range(80):
                    if self.proc.poll() is not None:
                        break
                    try:
                        if client.get(self.url+'/health',headers=self.headers).is_success:
                            return
                    except httpx.HTTPError:
                        pass
                    time.sleep(.15)
            self.stop()
            raise RuntimeError("Local model did not start")
        finally:
            path.unlink(missing_ok=True)

    def ready(self):
        return self.proc is not None and self.proc.poll() is None and bool(self.url)

    def choose(self,system,question,options):
        if not self.lock.acquire(timeout=10):
            raise RuntimeError('Local model busy')
        try:
            self.start()
            data={'messages':[{'role':'system','content':system},{'role':'user','content':question}],
                  'max_tokens':32,'temperature':0,'stream':False,
                  'json_schema':{'type':'object','properties':{'choice':{'type':'string','enum':options}},
                                 'required':['choice'],'additionalProperties':False}}
            with httpx.Client(trust_env=False,timeout=18) as client:
                result=client.post(self.url+'/v1/chat/completions',headers=self.headers,json=data)
                text=result.raise_for_status().json()['choices'][0]['message']['content']
            choice=json.loads(text)['choice']
            if choice not in options:
                raise ValueError('Unexpected response')
            return choice
        finally:
            self.lock.release()


model=LocalModel()

