import sys
import threading
import webbrowser
import uvicorn
import localdb
from app import app, seed

if __name__ == '__main__':
    localdb.start()
    seed()
    print('Student credentials:',localdb.HOME/'demo-accounts.txt')
    if '--no-browser' not in sys.argv:
        threading.Timer(1,webbrowser.open,args=['http://127.0.0.1:18785/']).start()
    uvicorn.run(app,host='127.0.0.1',port=18785,proxy_headers=False)

