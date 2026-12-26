"""Local import of AITU subject tables. No files are written by the reader."""
import csv
import io
import re
import zipfile
from decimal import Decimal, ROUND_HALF_UP

import openpyxl
import pdfplumber

LIMIT = 5 * 1024 * 1024
MARKS = {'A':4,'A-':3.67,'B+':3.33,'B':3,'B-':2.67,'C+':2.33,
         'C':2,'C-':1.67,'D+':1.33,'D':1,'F':0,'FX':0}
TERM = re.compile(r'(?:trimester|semester|триместр|семестр)\s*(\d+)\s*GPA\s*[-:]?\s*([0-4](?:[.,]\d+)?)?',re.I)
TOTAL = re.compile(r'(?:average performance|cumulative|overall|итоговый)\s*GPA\s*[-:]?\s*([0-4](?:[.,]\d+)?)',re.I)
ROW = re.compile(r'^(\d{1,3})[.)]?\s+(.+?)\s+(\d{1,2}(?:[.,]0+)?)\s+(\d{1,3}(?:[.,]\d+)?%?)\s+([A-Za-z]{1,3}[+-]?)\s+(\d+(?:[.,]\d+)?)(?:\s|$)')


class ImportProblem(ValueError):
    pass


def clean(value):
    return ' '.join(str(value if value is not None else '').replace('−','-').replace('–','-').split())


def number(value):
    try:
        d = Decimal(clean(value).replace(',','.').rstrip('%'))
        if d.is_finite() and 0 <= d <= 100 and d == d.quantize(Decimal('.01')):
            return int(d) if d == int(d) else float(d)
    except ArithmeticError:
        pass
    return None


def totals(rows):
    def group(items):
        credits = sum(r[2] for r in items if r[3] is not None)
        points = sum((Decimal(str(r[3]))*r[2] for r in items if r[3] is not None),Decimal(0))
        gpa = (points/credits).quantize(Decimal('.01'),rounding=ROUND_HALF_UP) if credits else None
        return dict(credits=credits,points=float(points),gpa=float(gpa) if gpa is not None else None)
    return dict(**group(rows),terms={str(t):group([r for r in rows if r[1]==t])
                                     for t in sorted({r[1] for r in rows})})


def pdf_lines(data):
    with pdfplumber.open(io.BytesIO(data)) as pdf:
        if not 1 <= len(pdf.pages) <= 20:
            raise ImportProblem('Use a PDF of 1–20 pages.')
        for page in pdf.pages:
            if not page.chars:
                raise ImportProblem('Image-only PDF page. Export a text PDF or paste the table.')
            tables = page.extract_tables()
            grid = [row for table in tables for row in table if row]
            lines = (page.extract_text(x_tolerance=2) or '').splitlines()
            marks = lambda lines: sum(bool(TERM.search(x)) for x in lines)
            joined = [' '.join(clean(c) for c in row) for row in grid]
            if (any(ROW.match(clean(x)) for x in joined) and marks(joined)>=marks(lines)
                and sum(bool(ROW.match(clean(x))) for x in joined)>=sum(bool(ROW.match(clean(x))) for x in lines)):
                yield from grid
                for line in lines:
                    if TOTAL.search(line):
                        yield [line]
            else:
                yield from wrapped_lines(lines)
            page.close()


def wrapped_lines(lines):
    # Keep subject titles that wrap before the marks. A summary closes the group.
    current = ''
    for line in lines:
        text=clean(line)
        if TERM.search(text) or TOTAL.search(text) or re.match(r'^\d{1,3}[.)]?\s',text):
            if current:
                yield [current]
            current=text
        elif current and not TERM.search(current) and not TOTAL.search(current) and not ROW.match(current):
            current+=' '+text
    if current:
        yield [current]


def source(data, ext):
    if ext == 'pdf':
        yield from pdf_lines(data)
    elif ext == 'xlsx':
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            if sum(i.file_size for i in archive.infolist())>25*1024*1024:
                raise ImportProblem('Workbook exceeds the expanded size limit.')
        book = openpyxl.load_workbook(io.BytesIO(data),read_only=True,data_only=True,keep_links=False)
        try:
            for sheet in book.worksheets:
                if sheet.sheet_state!='visible':
                    continue
                if (sheet.max_row or 0)>2000 or (sheet.max_column or 0)>100:
                    raise ImportProblem('Export just the transcript table.')
                yield from sheet.iter_rows(values_only=True)
        finally:
            book.close()
    elif ext in {'csv','txt','tsv'}:
        text = data.decode('utf-16' if data[:2] in (b'\xff\xfe',b'\xfe\xff') else 'utf-8-sig')
        delim = max(('\t',';',','),key=lambda c:sum(line.count(c)>=5 for line in text.splitlines()[:100]))
        yield from csv.reader(io.StringIO(text),delimiter=delim)
    else:
        raise ImportProblem('Choose PDF, XLSX, UTF-8 CSV, TSV or TXT.')


def parse(data, ext):
    if len(data)>LIMIT:
        raise ImportProblem('Maximum file size is 5 MB.')
    rows, pending, reported, notices, seen = [], [], {}, [], set()
    for index,raw in enumerate(source(data,ext)):
        if index>=2000 or len(rows)>=301:
            raise ImportProblem('Import up to 300 subjects and 2,000 lines.')
        cells=[clean(c) for c in raw]
        line=clean(' '.join(cells))
        if not line:
            continue
        term=TERM.search(line)
        total=TOTAL.search(line)
        if term:
            t=int(term[1])
            for item in pending:
                item['term']=t
            pending.clear()
            if term[2]:
                reported[str(t)]=number(term[2])
            continue
        if total:
            reported['overall']=number(total[1])
            continue
        if not re.match(r'^\d{1,3}[.)]?\s',line):
            continue
        m=ROW.match(line)
        if len(cells)>=6 and cells[0].isdigit() and cells[1] and (number(cells[2]) is not None or not m):
            seq,name,credits,percent,letter,points=cells[:6]
        elif m:
            seq,name,credits,percent,letter,points=m.groups()
        else:
            notices.append(f'Check line {index+1}. A numbered row could not be read.')
            continue
        n=int(seq)
        if n in seen or (seen and n!=max(seen)+1) or (not seen and n!=1):
            notices.append(f'Check numbering near subject {n}.')
        seen.add(n)
        name=re.split(r'\s+/\s*',name)[0].strip()
        if not name or len(name)>240 or '\x00' in name:
            raise ImportProblem('Check the subject title in row '+seq+'.')
        item=dict(name=name,term=None,credits=number(credits),percent=number(percent),
                  letter=letter.upper()[:6],points=number(points))
        pending.append(item)
        rows.append(item)
    if not rows:
        raise ImportProblem('No AITU rows found. Include the row number, subject, credits, percent, letter and grade points.')
    if pending:
        notices.append('Some trimester summaries were missing. Enter the trimester for each unassigned subject.')
    if len(rows)>300:
        raise ImportProblem('Import up to 300 subjects.')
    return dict(rows=rows,reported=reported,notices=notices,marks=MARKS)

