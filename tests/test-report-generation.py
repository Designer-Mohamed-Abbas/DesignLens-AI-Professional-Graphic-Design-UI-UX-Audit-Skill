import sys, json, pathlib, unittest, tempfile, hashlib
ROOT=pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0,str(ROOT/'scripts'))
from report_generator import markdown, to_html, to_pdf, score
from annotate_design import annotate
from PIL import Image
CASES=ROOT/'tests/visual-cases'
D=json.loads((CASES/'case4.json').read_text())
class T(unittest.TestCase):
    def test_markdown_sections(self):
        m=markdown(D)
        for h in ['Executive summary','Evaluation','Issue statistics','Detailed findings','Roadmap','Requires testing','DL-006']: self.assertIn(h,m)
    def test_score(self):
        self.assertIsNone(score(D)); self.assertEqual(score(json.loads((CASES/'case6.json').read_text())),87)
    def test_html_escapes(self):
        d=json.loads(json.dumps(D)); d['meta']['title']='<script>x</script>'
        self.assertNotIn('<script>',to_html(d,markdown(d)))
    def test_arabic_rtl(self):
        d=json.loads((ROOT/'examples/sample-findings-ar.json').read_text()); self.assertIn('dir="rtl"',to_html(d,markdown(d)))
    def test_annotation_keeps_original_and_size(self):
        src=CASES/'case4.png'; h=hashlib.sha256(src.read_bytes()).hexdigest()
        with tempfile.TemporaryDirectory() as t:
            out=pathlib.Path(t)/'a.png'; self.assertEqual(len(annotate(src,D,out)),6)
            self.assertEqual(Image.open(out).size,Image.open(src).size)
        self.assertEqual(hashlib.sha256(src.read_bytes()).hexdigest(),h)
        with self.assertRaises(ValueError): annotate(src,D,src)
    def test_pdf(self):
        try: import playwright
        except ImportError: self.skipTest('playwright missing')
        with tempfile.TemporaryDirectory() as t:
            p=pathlib.Path(t)/'r.pdf'; to_pdf(to_html(D,markdown(D)),p); self.assertEqual(p.read_bytes()[:4],b'%PDF')
unittest.main()
