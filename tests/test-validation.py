import sys, json, copy, pathlib, unittest
ROOT=pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0,str(ROOT/'scripts'))
from validate import validate
from contrast import ratio, hx
BASE=json.loads((ROOT/'tests/visual-cases/case4.json').read_text())
class T(unittest.TestCase):
    def bad(self,**kw):
        d=copy.deepcopy(BASE); d['findings'][0].update(kw); self.assertTrue(validate(d),kw)
    def test_all_cases_valid(self):
        for p in (ROOT/'tests/visual-cases').glob('*.json'): self.assertEqual(validate(json.loads(p.read_text())),[],p.name)
    def test_rejects(self):
        self.bad(source='MADE-UP'); self.bad(severity='Huge'); self.bad(confidence='Low'); self.bad(type='preference')
        self.bad(bbox=[.9,.9,.5,.5]); self.bad(observed=''); self.bad(why='see https://example.com'); self.bad(id='DL-002')
    def test_contrast(self):
        self.assertAlmostEqual(ratio(hx('#000'),hx('#fff')),21,2); self.assertLess(ratio(hx('#777'),hx('#fff')),4.5)
unittest.main()
