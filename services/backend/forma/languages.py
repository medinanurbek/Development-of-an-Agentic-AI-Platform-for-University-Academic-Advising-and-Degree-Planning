"""Shared display-only labels. Academic identifiers, stored grades and messages stay intact."""
from pathlib import Path
import re
from degree import PLAN


def load_labels():
    labels = {}
    for row in Path(__file__).with_name("translations.tsv").read_text("utf8").splitlines():
        key, ru, kk = row.split("\t")
        if key in labels or not all((key,ru,kk)):
            raise ValueError(key)
        labels[key] = [ru,kk]
    # Catalogue aliases follow the choices in Russian, then Kazakh.
    for item in PLAN["requirements"]:
        names = item["choices"]
        aliases = item.get("aliases",[])
        n = len(names)
        if len(aliases)>=2*n and item["id"]!="FA-1":
            for j,name in enumerate(names):
                labels[name] = [aliases[j],aliases[j+n]]
    for n in (1,2):
        labels[f"Kazakh Language {n}"] = [f"Казахский язык {n}",f"Қазақ тілі {n}"]
        labels[f"Russian Language {n}"] = [f"Русский язык {n}",f"Орыс тілі {n}"]
    labels.update({
        "Philosophy":["Философия","Философия"],
        "Psychology":["Психология","Психология"],
        "WEB Technologies 2 (Back End)":["Веб-технологии 2 (бэкенд)","Веб-технологиялар 2 (бэкенд)"],
        "Blockchain Technologies 2":["Блокчейн-технологии 2","Блокчейн технологиялары 2"],
        "Advanced Operating Systems":["Продвинутые операционные системы","Жетілдірілген операциялық жүйелер"],
        "Capstone Project":["Итоговый проект","Қорытынды жоба"],
        "Diploma project and defence":["Написание и защита дипломного проекта","Дипломдық жобаны жазу және қорғау"],
        "Comprehensive examination":["Комплексный экзамен","Кешенді емтихан"],
        "Advanced Programming 1":labels["Advanced programming 1"],
    })
    return labels


LABELS = load_labels()


def translate(text, language):
    if language not in ("kk","ru"):
        return text
    parts = text.strip().split(" · ")
    ix = int(language=="kk")
    return text[:len(text)-len(text.lstrip())]+" · ".join(
        LABELS.get(p,[p,p])[ix] for p in parts
    )+text[len(text.rstrip()):]


def kk(text):
    if text.startswith("Terms "):
        a,b,rest = re.fullmatch(r"Terms (\d+) and (\d+) · (.*)",text).groups()
        return f"{a} және {b}-триместрлер · {rest}"
    if " credits matched. " in text:
        a,b,c,d = re.findall(r"\d+",text)
        return f"{b} кредиттің {a} кредиті есептелді. {c} кредит қалды, соның ішінде {d} кредит таңдау пәндеріне тиесілі."
    if " at capacity." in text:
        return text.split(" at capacity.")[0]+" — жүктеме шегіне жетті. Кредит қоспас бұрын бір пәнді ауыстырып, қайта тексеріңіз."
    if text.startswith("Requires an earlier pass in "):
        return "Алдымен тапсырыңыз — "+text.removeprefix("Requires an earlier pass in ").replace(" or "," немесе ")
    if " credits exceed the " in text:
        used,cap = re.findall(r"\d+",text)
        return f"Кредит шегі {cap}, жоспарда {used} кредит."
    return translate(text, "kk")
