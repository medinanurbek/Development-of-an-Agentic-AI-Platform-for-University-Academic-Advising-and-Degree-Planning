"""Windows x64. Run with py start.py or py start.py --evidence."""
import argparse
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request
import venv
import zipfile
import webbrowser

ROOT = Path(__file__).resolve().parent
CACHE = Path(os.environ.get('LOCALAPPDATA',Path.home())) / 'AITU-PA2-PoC'
MODEL = '74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db'
RUNTIME = 'ccda6033fdd95d62093ff3239e4ffc5edaf4eb08691e7457c2bc840f85c8e545'


def asset(name,url,digest):
    target = CACHE / name
    if not target.exists():
        print('Downloading',name,flush=True)
        part = target.with_suffix('.part')
        with urllib.request.urlopen(url,timeout=120) as src, part.open('wb') as dst:
            shutil.copyfileobj(src,dst)
    else:
        part = target
    with part.open('rb') as file:
        if hashlib.file_digest(file,'sha256').hexdigest()!=digest:
            raise ValueError(f'Checksum mismatch. Check and remove {part} before retrying.')
    if part != target:
        part.replace(target)
    return target


def launch():
    parser=argparse.ArgumentParser()
    parser.add_argument('--evidence',action='store_true')
    parser.add_argument('--no-browser',action='store_true')
    args=parser.parse_args()
    os.chdir(ROOT)
    CACHE.mkdir(exist_ok=True)
    if sys.prefix == sys.base_prefix:
        env=ROOT/'.venv'
        exe=env/'Scripts/python.exe'
        if not exe.exists():
            venv.create(env,with_pip=True)
        subprocess.check_call([exe,'-m','pip','install','--disable-pip-version-check','-r','requirements.txt'])
        return subprocess.call([exe, __file__, *sys.argv[1:]])
    import httpx
    import uvicorn
    weights=asset('qwen-poc.gguf','https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/resolve/main/qwen2.5-0.5b-instruct-q4_k_m.gguf',MODEL)
    binary=asset('llama-poc.zip','https://github.com/ggml-org/llama.cpp/releases/download/b13683/llama-b13683-bin-win-cpu-x64.zip',RUNTIME)
    with tempfile.TemporaryDirectory(dir=CACHE,ignore_cleanup_errors=True) as folder:
        with zipfile.ZipFile(binary) as archive:
            archive.extractall(folder)
        cmd=[Path(folder)/'llama-server.exe','-m',weights,'--host','127.0.0.1','--port','18783',
             '-c','2048','-t','4','-np','1','--no-webui','--alias','qwen-poc']
        with (CACHE/'runtime.log').open('w') as log:
            proc=subprocess.Popen(cmd,stderr=log,stdout=log)
            try:
                for _ in range(120):
                    time.sleep(.5)
                    if proc.poll() is not None:
                        raise RuntimeError(f'See {log.name}. Check port 18783.')
                    try:
                        if httpx.get('http://127.0.0.1:18783/health',timeout=1,trust_env=False).is_success:
                            break
                    except httpx.HTTPError:
                        continue
                else:
                    raise TimeoutError('Local model failed to start')
                if args.evidence:
                    import evidence_run
                    evidence_run.run()
                else:
                    if not args.no_browser:
                        import threading
                        threading.Timer(2,webbrowser.open,args=('http://127.0.0.1:18784/',)).start()
                    uvicorn.run('main:app',host='127.0.0.1',port=18784)
            finally:
                proc.terminate()
                proc.wait()


if __name__=='__main__':
    sys.exit(launch())

