import unittest
from io import BytesIO

from openpyxl import Workbook
from reportlab.pdfgen.canvas import Canvas

from transcript import parse, ImportProblem


class Formats(unittest.TestCase):
    def test_csv(self):
        table = ('№;Subject name;Credits;Mark\n1;English 2 / Английский;5;85;B+;3,33;Good\n'
                 'Trimester 2 GPA - 3,33\nAverage performance GPA - 3.33')
        result = parse(table.encode('utf-8-sig'),'csv')
        self.assertEqual(result['reported'],{'2':3.33,'overall':3.33})
        self.assertEqual(result['rows'][0]['points'],3.33)

    def test_workbook(self):
        stream = BytesIO()
        wb = Workbook()
        wb.active.append([1,'Calculus 1 / Анализ 1',5,90,'A-',3.67,'Excellent'])
        wb.active.append(['Trimester 3 GPA - 3.67'])
        wb.save(stream)
        self.assertEqual(parse(stream.getvalue(),'xlsx')['rows'][0],
                         dict(name='Calculus 1',term=3,credits=5,percent=90,letter='A-',points=3.67))

    def test_pdf(self):
        stream = BytesIO()
        c = Canvas(stream)
        c.drawString(15,700,'1 Programming 1 /')
        c.drawString(15,680,'Other name 5 89 B+ 3.33 Good')
        c.showPage()
        c.drawString(15,700,'2 Art 2 95 A 4 Excellent')
        c.drawString(15,670,'Trimester 1 GPA - 3.52')
        c.save()
        data = parse(stream.getvalue(),'pdf')
        self.assertEqual([r['name'] for r in data['rows']],['Programming 1','Art'])
        self.assertEqual([r['term'] for r in data['rows']],[1,1])

    def test_incomplete(self):
        result = parse(b"1\tArt\t5\t90\tA-\t\tGood\n","tsv")
        self.assertIsNone(result['rows'][0]['points'])
        self.assertIsNone(result['rows'][0]['term'])
        self.assertTrue(result['notices'])
        with self.assertRaises(ImportProblem):
            parse(b"no records","csv")

