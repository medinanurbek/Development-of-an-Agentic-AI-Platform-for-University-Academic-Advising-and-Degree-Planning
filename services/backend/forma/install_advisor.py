"""Download pinned Windows inference runtime and model outside Git."""
import hashlib
import time
import zipfile
from concurrent.futures import ThreadPoolExecutor
import httpx
from localdb import HOME

ROOT = HOME / 'advisor'
MODEL = ROOT / 'Qwen2.5-1.5B-Instruct-Q4_K_M.gguf'
RUNTIME = ROOT / 'runtime'
BINARY = RUNTIME / 'llama-server.exe'


def fetch(url, dest, size, checksum):
    if dest.exists() and hashlib.file_digest(dest.open("rb"),"sha256").hexdigest()==checksum:
        return
    step=8*1024**2
    def part(offset):
        path=dest.with_suffix('.part'+str(offset))
        last=min(size,offset+step)-1
        if path.exists() and path.stat().st_size==last-offset+1:
            return path
        for n in range(4):
            try:
                r=httpx.get(url,headers={'Range':f'bytes={offset}-{last}'},follow_redirects=True,timeout=90)
                if r.status_code==200 and size<40000000 and len(r.content)==size:
                    data=r.content[offset:last+1]
                elif r.status_code==206 and r.headers.get("content-range")==f"bytes {offset}-{last}/{size}":
                    data=r.content
                else:
                    raise RuntimeError(f'Unexpected response {r.status_code} {r.headers.get("content-range")}')
                if len(data)!=last-offset+1:
                    raise RuntimeError('Incomplete download')
                path.write_bytes(data)
                return path
            except Exception:
                if n==3:
                    raise
                time.sleep(1+n)
    with ThreadPoolExecutor(6) as pool:
        parts=list(pool.map(part,range(0,size,step)))
    tmp=dest.with_suffix(".tmp")
    with tmp.open("wb") as f:
        for path in parts:
            f.write(path.read_bytes())
    with tmp.open("rb") as f:
        valid=hashlib.file_digest(f,"sha256").hexdigest()==checksum
    for path in parts:
        path.unlink()
    if not valid:
        raise ValueError("Download integrity check failed")
    tmp.replace(dest)


if __name__=="__main__":
    ROOT.mkdir(exist_ok=True,parents=True)
    archive=ROOT/'llama.zip'
    fetch('https://github.com/ggml-org/llama.cpp/releases/download/b13723/llama-b13723-bin-win-cpu-x64.zip',
          archive,27791715,'79af08e3ce39df2de79030790e33036a82304c25cabcf662e769d38e23b8b2b2')
    with zipfile.ZipFile(archive) as z:
        for entry in z.infolist():
            if entry.filename.endswith(('.dll','llama-server.exe')):
                entry.filename=entry.filename.split('/')[-1]
                z.extract(entry,RUNTIME)
    print("Runtime verified",flush=True)
    fetch('https://huggingface.co/bartowski/Qwen2.5-1.5B-Instruct-GGUF/resolve/9eadc66189c7641e1ddd226b8267a9119b2ce2d4/'+MODEL.name,
          MODEL,986048768,'1adf0b11065d8ad2e8123ea110d1ec956dab4ab038eab665614adba04b6c3370')
    print("Model verified")

