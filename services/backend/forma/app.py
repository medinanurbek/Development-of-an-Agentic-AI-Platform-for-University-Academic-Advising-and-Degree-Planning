"""Forma local application. Each request resolves its owner from a server session."""
import hashlib
import secrets
import threading
import time
from typing import Annotated, Literal
from uuid import UUID, uuid4

from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError
from fastapi import FastAPI, HTTPException, Request, Response
from fastapi.responses import JSONResponse
from psycopg.types.json import Jsonb
from pydantic import BaseModel, ConfigDict, Field
from starlette.middleware.trustedhost import TrustedHostMiddleware

from localdb import HOME, connect
from ui import page, script
from degree import audit
from planner import RequestPlan, build
from advisor import advise, redact
import masters
from fastapi.concurrency import run_in_threadpool
from transcript import LIMIT, ImportProblem, parse, totals

app = FastAPI(title="Forma")
app.add_middleware(TrustedHostMiddleware, allowed_hosts=["127.0.0.1"])
ph = PasswordHasher()
dummy = ph.hash(secrets.token_hex(20))
cookie = "forma_sid"
attempts = []
lock = threading.Lock()


@app.middleware("http")
async def protect(request: Request, call_next):
    if request.method != "GET" and (
        request.headers.get("X-Forma") != "1" or
        request.headers.get("origin", "http://127.0.0.1:18785") != "http://127.0.0.1:18785"
    ):
        return JSONResponse({"detail": "Invalid request"}, 403)
    response = await call_next(request)
    response.headers.update({"Cache-Control": "no-store", "X-Frame-Options": "DENY",
                             "X-Content-Type-Options": "nosniff"})
    return response


@app.get("/")
def index():
    return Response(page(), media_type="text/html")


@app.get("/auth.js")
def javascript():
    return Response(script, media_type="application/javascript")


class Input(BaseModel):
    model_config = ConfigDict(extra="forbid", allow_inf_nan=False)


class Credentials(Input):
    login: str = Field(pattern=r"^[a-z0-9_]{3,24}$")
    password: str = Field(min_length=1, max_length=128)


class Registration(Credentials):
    password: str = Field(min_length=10, max_length=128)


Code = Annotated[str, Field(pattern="^[A-Z0-9]{1,12}$")]
Term = Annotated[int, Field(ge=1, le=12, strict=True)]
Credits = Annotated[int, Field(ge=1, le=60, strict=True)]
Grade = Annotated[float, Field(ge=0, le=4, strict=True)]
Title = Annotated[str, Field(min_length=1,max_length=240,pattern=r"^[^\x00-\x1F]+$")]
Percent = Annotated[float, Field(ge=0,le=100,strict=True)]
Letter = Annotated[str, Field(pattern=r"^[A-Z]{1,3}[+-]?$")]
Attempt = tuple[Code, Term, Credits, Grade | None]
Imported = tuple[Code, Term, Credits, Grade | None, Title, Percent | None, Letter | None]
Grades = Annotated[list[Attempt | Imported], Field(max_length=300)]
Scenario = tuple[Annotated[str, Field(min_length=1, max_length=32)], Annotated[int, Field(ge=1, le=120)], Grade]
Message = Annotated[str, Field(max_length=5000)]


class Workspace(Input):
    rev: int = Field(ge=1)
    grades: Grades
    draft: Grades | None
    plan: list[list[Literal["B","C","D","E","F"]]] = Field(min_length=2, max_length=2)
    scenarios: tuple[Scenario, Scenario]
    base: tuple[int, float, int]
    history: list[tuple[Message, Message]] = Field(max_length=500)
    offline: bool


class Update(Input):
    version: int
    state: Workspace


def create(db, login, password, rows):
    points = sum(r[2]*r[3] for r in rows)
    credits = sum(r[2] for r in rows)
    state = Workspace(rev=1, grades=rows, draft=None, plan=[["C","E"],["B","D"]],
                      scenarios=[("Scenario X",10,4),("Scenario Y",10,2)],
                      base=(1,points,credits), history=[], offline=False)
    uid = uuid4()
    if not db.execute("""INSERT INTO students(id,login,display_name,password_hash,workspace)
        VALUES(%s,%s,%s,%s,%s) ON CONFLICT(login) DO NOTHING RETURNING id""",
        (uid,login,login.capitalize(),ph.hash(password),Jsonb(state.model_dump()))).fetchone():
        raise HTTPException(409,"Choose a different username.")
    db.execute("INSERT INTO record_revisions(owner,revision,grades) VALUES(%s,1,%s)",(uid,Jsonb(rows)))
    return uid


def seed():
    with connect() as db:
        for login,y,z in [("amina",0,2),("daniyar",4,3)]:
            if db.execute("SELECT id FROM students WHERE login=%s",(login,)).fetchone():
                continue
            password = secrets.token_hex(8)
            create(db,login,password,[["A",1,5,4],["X",1,10,3],["Y",2,5,y],["Z",2,10,z]])
            with (HOME/"demo-accounts.txt").open("a",encoding="utf8") as out:
                out.write(f"Username   {login}\nPassword   {password}\n\n")


def digest(token):
    return hashlib.sha256(token.encode()).digest()


def throttle():
    with lock:
        now = time.monotonic()
        attempts[:] = [t for t in attempts if now-t < 60]
        if len(attempts) >= 30:
            raise HTTPException(429,"Try again in one minute.")
        attempts.append(now)


def session(db, request, response, uid):
    token = secrets.token_urlsafe(32)
    db.execute("DELETE FROM sessions WHERE expires<=now() OR digest=%s",
               (digest(request.cookies.get(cookie,"")),))
    db.execute("INSERT INTO sessions VALUES(%s,%s,now()+interval '8 hours')",(digest(token),uid))
    response.set_cookie(cookie, token, httponly=True, samesite="strict", max_age=28800)
    return profile(db, uid)


def owner(db, request, uid=None):
    row = db.execute("SELECT owner FROM sessions WHERE digest=%s AND expires>now() FOR SHARE",
                     (digest(request.cookies.get(cookie,"")),)).fetchone()
    if not row:
        raise HTTPException(401,"Sign in again.")
    if uid is not None and uid != row[0]:
        raise HTTPException(403,"This workspace belongs to another account.")
    return row[0]


def latest_plan(db,uid):
    row=db.execute("SELECT plan,version FROM degree_plans WHERE owner=%s ORDER BY version DESC LIMIT 1",(uid,)).fetchone()
    return dict(row[0],savedVersion=row[1]) if row else None


def conversation(db,uid):
    rows=db.execute("""SELECT id,question,result FROM advisor_turns
                       WHERE owner=%s ORDER BY id DESC LIMIT 30""",(uid,)).fetchall()
    return [dict(id=n,question=q,**r) for n,q,r in reversed(rows)]


def masters_view(db,uid,state):
    raw,version=db.execute("SELECT masters_profile, masters_version FROM students WHERE id=%s",(uid,)).fetchone()
    return dict(**masters.catalogue(state,masters.Preferences(**raw).model_dump()),version=version)


class MastersUpdate(Input):
    version:int
    prefs:masters.Preferences


@app.put("/api/students/{uid}/masters")
def save_masters(uid:UUID,body:MastersUpdate,request:Request):
    with connect() as db:
        owner(db,request,uid)
        row=db.execute("""UPDATE students SET masters_profile=%s,masters_version=masters_version+1,
                          version=version+1 WHERE id=%s AND version=%s RETURNING version,workspace""",
                       (Jsonb(body.prefs.model_dump()),uid,body.version)).fetchone()
        if not row:
            raise HTTPException(409,"Your profile changed. Reload before saving.")
        return dict(version=row[0],masters=masters_view(db,uid,row[1]))


def profile(db, uid):
    login,name,version,state = db.execute(
        "SELECT login,display_name,version,workspace FROM students WHERE id=%s",(uid,)).fetchone()
    return dict(id=uid,login=login,name=name,version=version,state=state,summary=totals(state["grades"]),
                audit=audit(state["grades"],state["rev"]),planner=latest_plan(db,uid),
                conversation=conversation(db,uid),masters=masters_view(db,uid,state))


class Question(Input):
    version: int
    language: Literal["en","ru","kk"] | None = None
    question: str = Field(min_length=1,max_length=480)


@app.post("/api/students/{uid}/advisor")
def ask_advisor(uid: UUID,body: Question,request: Request):
    with connect() as db:
        owner(db,request,uid)
        version,login,name,state=db.execute(
            "SELECT version,login,display_name,workspace FROM students WHERE id=%s FOR SHARE",(uid,)).fetchone()
        if version!=body.version:
            raise HTTPException(409,"Reload the latest record before asking.")
        question=redact(body.question,[login,name,uid,request.cookies.get(cookie)])
        if not question or '\x00' in question:
            raise HTTPException(422,"Enter an academic question.")
        plan=latest_plan(db,uid)
        last=db.execute("SELECT max(id) FROM advisor_turns WHERE owner=%s",(uid,)).fetchone()[0]
        plan_version=db.execute("SELECT max(version) FROM degree_plans WHERE owner=%s",(uid,)).fetchone()[0]
        previous=db.execute("SELECT result FROM advisor_turns WHERE owner=%s AND id=%s",(uid,last)).fetchone()
        report=masters_view(db,uid,state)
    result=advise(question,state,plan,previous=previous[0] if previous else None,report=report,language=body.language)
    if any(t["tool"]=="masters" for t in result['trace']):
        result.update(mastersVersion=report['version'],snapshot=report['snapshot'],asOf=report['asOf'])
    result.update(planVersion=plan_version,catalogue=audit([],0)["version"])
    with connect() as db:
        owner(db,request,uid)
        current=db.execute("SELECT version FROM students WHERE id=%s FOR UPDATE",(uid,)).fetchone()[0]
        if current!=version or last!=db.execute("SELECT max(id) FROM advisor_turns WHERE owner=%s",(uid,)).fetchone()[0]:
            raise HTTPException(409,"Your data changed. Reload and ask again.")
        db.execute("INSERT INTO advisor_turns(owner,record_version,question,result) VALUES(%s,%s,%s,%s)",
                   (uid,version,question,Jsonb(result)))
        return conversation(db,uid)


@app.delete("/api/students/{uid}/advisor")
def clear_conversation(uid: UUID,request: Request):
    with connect() as db:
        owner(db,request,uid)
        db.execute("DELETE FROM advisor_turns WHERE owner=%s",(uid,))
    return []


@app.post("/api/students/{uid}/plan")
def plan_record(uid: UUID, body: RequestPlan, request: Request):
    with connect() as db:
        owner(db,request,uid)
        version,state=db.execute("SELECT version,workspace FROM students WHERE id=%s FOR UPDATE",(uid,)).fetchone()
        if version!=body.version:
            raise HTTPException(409,"Your record changed. Reload before planning.")
        if body.start<=max((r[1] for r in state['grades'] if r[3] is not None),default=0):
            raise HTTPException(422,"Start after the last graded trimester.")
        try:
            result=build(audit(state["grades"],state["rev"]),body)
        except ValueError as exc:
            raise HTTPException(422,str(exc))
        db.execute("INSERT INTO degree_plans(owner,version,plan) VALUES(%s,%s,%s)",
                   (uid,version+1,Jsonb(result)))
        db.execute("UPDATE students SET version=version+1 WHERE id=%s",(uid,))
        return dict(version=version+1,planner=dict(result,savedVersion=version+1))


@app.post("/api/register")
def register(body: Registration, request: Request, response: Response):
    throttle()
    with connect() as db:
        return session(db,request,response,create(db,body.login,body.password,[]))


@app.post("/api/login")
def login(body: Credentials, request: Request, response: Response):
    throttle()
    with connect() as db:
        row = db.execute("SELECT id,password_hash FROM students WHERE login=%s",(body.login,)).fetchone()
        try:
            ph.verify(row[1] if row else dummy,body.password)
        except VerifyMismatchError:
            raise HTTPException(401,"Incorrect username or password.")
        if not row:
            raise HTTPException(401,"Incorrect username or password.")
        return session(db,request,response,row[0])


@app.post("/api/logout")
def logout(request: Request, response: Response):
    with connect() as db:
        db.execute("DELETE FROM sessions WHERE digest=%s",(digest(request.cookies.get(cookie,"")),))
    response.delete_cookie(cookie)
    return {"ok":True}


@app.get("/api/me")
def me(request: Request):
    with connect() as db:
        return profile(db,owner(db,request))


@app.get("/api/students/{uid}/scenarios")
def scenarios(uid: UUID, request: Request):
    with connect() as db:
        owner(db,request,uid)
        state=db.execute("SELECT workspace FROM students WHERE id=%s",(uid,)).fetchone()[0]
        return dict(base=state["base"],scenarios=state["scenarios"],revision=state["rev"])


@app.get("/api/students/{uid}/revisions")
def revisions(uid: UUID, request: Request):
    with connect() as db:
        owner(db,request,uid)
        return db.execute("SELECT revision,grades,confirmed_at FROM record_revisions WHERE owner=%s ORDER BY revision",(uid,)).fetchall()


@app.put("/api/students/{uid}")
def update(uid: UUID, body: Update, request: Request):
    with connect() as db:
        owner(db,request,uid)
        version,old = db.execute("SELECT version,workspace FROM students WHERE id=%s FOR UPDATE",(uid,)).fetchone()
        if body.version != version:
            raise HTTPException(409,"Another tab saved changes. Reload before editing.")
        state = body.state.model_dump(mode="json")
        grades = state["grades"]
        if state["rev"] == old["rev"]+1:
            if not grades or grades!=old["draft"] or state["draft"] is not None or len({r[0] for r in grades})!=len(grades):
                raise HTTPException(422,"Confirm a saved draft with unique courses.")
            db.execute("INSERT INTO record_revisions(owner,revision,grades,summary) VALUES(%s,%s,%s,%s)",
                       (uid,state["rev"],Jsonb(grades),Jsonb(totals(grades))))
        elif state["rev"]!=old["rev"] or grades!=old["grades"]:
            raise HTTPException(422,"Save a draft first.")
        db.execute("UPDATE students SET workspace=%s,version=version+1 WHERE id=%s",(Jsonb(state),uid))
        return {"version":version+1,"summary":totals(grades),"audit":audit(grades,state["rev"]),
                "masters":masters_view(db,uid,state)}


@app.post("/api/students/{uid}/transcript/preview")
async def preview(uid: UUID, request: Request):
    with connect() as db:
        owner(db,request,uid)
    size=request.headers.get("content-length","")
    if not size.isdigit() or int(size)>LIMIT:
        raise HTTPException(413,"Select a file up to 5 MB.")
    ext=request.headers.get("X-Format","").lower()
    data=await request.body()
    try:
        return await run_in_threadpool(parse,data,ext)
    except ImportProblem as exc:
        raise HTTPException(422,str(exc))
    except Exception:
        raise HTTPException(422,"Cannot read this file. Try an unlocked text PDF or paste the table.")


class Subject(Input):
    name: Title
    term: Term
    credits: Credits
    percent: Percent
    letter: Letter
    points: Grade


class Confirmation(Input):
    version: int
    rows: list[Subject] = Field(min_length=1,max_length=300)


@app.post("/api/students/{uid}/transcript/confirm")
def import_record(uid: UUID, body: Confirmation, request: Request):
    with connect() as db:
        owner(db,request,uid)
        version,state=db.execute("SELECT version,workspace FROM students WHERE id=%s FOR UPDATE",(uid,)).fetchone()
        if version!=body.version or state["draft"] is not None:
            raise HTTPException(409,"Resolve any outstanding draft or reload the latest record first.")
        grades=[]
        seen=set()
        for n,r in enumerate(body.rows,1):
            key=(r.term,' '.join(r.name.casefold().split()))
            if not key[1] or key in seen or round(r.points,2)!=r.points:
                raise HTTPException(422,f"Check subject {n} for an empty name, duplicate or invalid points.")
            seen.add(key)
            grades.append([f"TR{n:03}",r.term,r.credits,r.points,r.name.strip(),r.percent,r.letter])
        summary=totals(grades)
        state.update(rev=state["rev"]+1,grades=grades)
        state["base"]=[state["rev"],summary["points"],summary["credits"]]
        db.execute("""INSERT INTO record_revisions(owner,revision,grades,summary,source)
                      VALUES(%s,%s,%s,%s,'transcript')""",(uid,state["rev"],Jsonb(grades),Jsonb(summary)))
        db.execute("UPDATE students SET workspace=%s,version=version+1 WHERE id=%s",(Jsonb(state),uid))
        return profile(db,uid)

