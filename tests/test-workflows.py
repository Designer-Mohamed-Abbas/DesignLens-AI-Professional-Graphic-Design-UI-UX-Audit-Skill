import sys, os, json, copy, pathlib, unittest, subprocess, tempfile
ROOT=pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0,str(ROOT/'scripts'))
from compare import recheck, compare, load
from report_generator import markdown, to_html
C=ROOT/'tests/visual-cases'
class T(unittest.TestCase):
    def test_recheck(self):
        old,new=load(C/'case3.json'),load(C/'case3-fixed.json')
        self.assertIn('Not fixed',recheck(old,new))
        d=copy.deepcopy(new); d['meta']['recheck'].pop()
        with self.assertRaises(ValueError): recheck(old,d)
        d=copy.deepcopy(new); d['meta']['recheck'][1]['status']='Fixed'
        with self.assertRaises(ValueError): recheck(old,d)
    def test_compare(self):
        self.assertIn('| hierarchy | 0 | 5 |',compare(load(C/'case2.json'),load(C/'case2-fixed.json')))
        with self.assertRaises(ValueError): compare(load(C/'case2.json'),load(C/'case3.json'))
    def test_arabic_and_english_reports(self):
        for lang,head in [('ar','الملخص التنفيذي'),('uiux','Executive summary')]:
            d=load(ROOT/f'examples/sample-findings-{lang}.json'); page=to_html(d,markdown(d))
            self.assertIn(head,page); self.assertIn('<a href="https://',page); self.assertNotIn('](http',page)
    def test_pdf_without_chromium(self):
        with tempfile.TemporaryDirectory() as t:
            r=subprocess.run([sys.executable,str(ROOT/'scripts/report_generator.py'),str(C/'case3.json'),'--out',f'{t}/r','--formats','pdf'],
                env={**os.environ,'PLAYWRIGHT_BROWSERS_PATH':f'{t}/none','DESIGNLENS_CHROMIUM':''},capture_output=True,text=True)
            self.assertEqual(r.returncode,1); self.assertIn('playwright',r.stderr.lower()); self.assertTrue(pathlib.Path(f'{t}/r.html').exists())
unittest.main()
