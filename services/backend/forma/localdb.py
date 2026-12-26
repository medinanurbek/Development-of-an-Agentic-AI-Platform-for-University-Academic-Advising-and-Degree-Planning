"""Portable PostgreSQL for the local Windows demonstration."""
import base64
import hashlib
import os
import secrets
import subprocess
import tarfile
import urllib.request
from pathlib import Path

import psycopg
from psycopg import sql

HOME = Path(os.environ['LOCALAPPDATA']) / 'FormaPA2'
BIN = HOME / 'package/native/bin'
DATA = HOME / 'data'
PORT = 55438
URL = 'https://registry.npmjs.org/@embedded-postgres/windows-x64/-/windows-x64-17.12.0-beta.19.tgz'
SHA = 'BAbR0nRsyJZs/4wO7b5fyF3HsrhTevEo74zUr5nmFS+zX1s7MbrIOVSos0fGQoLNmpP1Ljj+Jik0B3JDz6xx9w=='


def secret(name):
    path = HOME / name
    if not path.exists():
        path.write_text(secrets.token_urlsafe(32), encoding='ascii')
    return path.read_text(encoding='ascii').strip()


def connect(admin=False):
    return psycopg.connect(host='127.0.0.1', port=PORT, dbname='postgres' if admin else 'forma',
                           user='forma_admin' if admin else 'forma_app',
                           password=secret('admin.key' if admin else 'app.key'), connect_timeout=4)


def start():
    HOME.mkdir(exist_ok=True)
    if not (BIN/'pg_ctl.exe').exists():
        archive = HOME/'pg.tgz'
        urllib.request.urlretrieve(URL, archive)
        if base64.b64encode(hashlib.sha512(archive.read_bytes()).digest()).decode() != SHA:
            raise ValueError('PostgreSQL archive digest mismatch')
        with tarfile.open(archive) as tg:
            tg.extractall(HOME, filter='data')
    if not (DATA/'PG_VERSION').exists():
        secret('admin.key')
        subprocess.run([BIN/'initdb.exe','-D',DATA,'-U','forma_admin','--locale=C',
                        '-E','UTF8','-A','scram-sha-256','--pwfile',HOME/'admin.key'],check=True)
    if subprocess.run([BIN/'pg_ctl.exe','-D',DATA,'status'],stdout=subprocess.DEVNULL).returncode:
        subprocess.run([BIN/'pg_ctl.exe','-D',DATA,'-l',HOME/'postgres.log',
                        '-o',f'-h 127.0.0.1 -p {PORT}','-w','start'],check=True)
    with connect(True) as db:
        db.autocommit=True
        if not db.execute("SELECT 1 FROM pg_roles WHERE rolname='forma_app'").fetchone():
            db.execute(sql.SQL("CREATE ROLE forma_app LOGIN PASSWORD {}").format(sql.Literal(secret('app.key'))))
        if not db.execute("SELECT 1 FROM pg_database WHERE datname='forma'").fetchone():
            db.execute("CREATE DATABASE forma OWNER forma_app")
    with connect() as db:
        db.execute(Path(__file__).with_name('schema.sql').read_text(encoding='utf8'))


if __name__=='__main__':
    start()

