from dataclasses import asdict
from typing import Literal
from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel, ConfigDict
from pathlib import Path
import adviser as a

app = FastAPI(title="Academic advising • synthetic PoC")


class Scenario(BaseModel):
    model_config = ConfigDict(extra='forbid')
    fixture: Literal[*a.FIXTURES] = 'P08'


class Request(Scenario):
    example: Literal[*a.EXAMPLES]
    fault: Literal['none', 'model', 'gpa', 'plan'] = 'none'


@app.get('/')
def index():
    return FileResponse(Path(__file__).with_name('index.html'))


@app.get('/catalog')
def catalog():
    return dict(questions=a.EXAMPLES, fixtures={k: asdict(s) for k,s in a.FIXTURES.items()})


@app.post('/advice')
def advice(r: Request):
    return a.advise(a.EXAMPLES[r.example], r.fixture, r.fault)


@app.post('/calculations')
def calculate(r: Scenario):
    return a.gpa(a.FIXTURES[r.fixture])


@app.post('/plans/check')
def validate(r: Scenario):
    return a.plan(a.FIXTURES[r.fixture])

