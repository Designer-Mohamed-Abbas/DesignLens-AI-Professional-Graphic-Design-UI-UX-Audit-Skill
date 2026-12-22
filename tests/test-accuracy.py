import sys, json, copy, pathlib, unittest, tempfile
ROOT=pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0,str(ROOT/'scripts'))
from validate import validate
from contrast import check_regions, evaluate, hx
RW=ROOT/'tests/real-world'
BASE=json.loads((ROOT/'tests/visual-cases/case3.json').read_text())
class T(unittest.TestCase):
    def bad(self,edit):
        d=copy.deepcopy(BASE); edit(d['findings'][0]); self.assertTrue(validate(d))
    def test_validator_rules(self):
        self.bad(lambda f:f['measurement'].update(ratio=3.9))
        self.bad(lambda f:f.pop('measurement'))
        self.bad(lambda f:f.update(basis='estimated'))
        self.bad(lambda f:(f.update(basis='estimated'),f['measurement'].update(method='pixels')))
        self.bad(lambda f:f.update(observed='The button does not respond.'))
        self.bad(lambda f:f.pop('basis'))
    def test_estimate_verdicts(self):
        self.assertEqual(evaluate(hx('#777'),hx('#fff'),method='pixels')['verdict'],'borderline')
        self.assertEqual(evaluate(hx('#000'),hx('#fff'),method='pixels',reliable=False)['verdict'],'inconclusive')
        self.assertEqual(evaluate(hx('#fefefe'),hx('#f4f4f4'),method='pixels')['verdict'],'inconclusive')
    def test_against_axe_on_third_party_css(self):
        """Stored screenshots and stored axe-core ratios: a decided estimate must agree."""
        rows=json.loads((RW/'oracle-results.json').read_text())
        clear={r['target']:r['axe_ratio'] for r in rows if r['page']=='bootstrap-ar' and r.get('box')}
        regions=[r for r in rows if r['page']=='bootstrap-ar' and r.get('box')]
        for got,r in zip(check_regions(RW/'bootstrap-ar.png',[dict(box=r['box'],label=r['target']) for r in regions]),regions):
            if got['verdict'] in ('pass','fail'): self.assertEqual(got['verdict']=='pass',clear[r['target']]>=4.5,r['target'])
        for r in rows:
            if r['axe_ratio'] and r['verdict'] in ('pass','fail'): self.assertEqual(r['verdict']=='pass',r['axe_ratio']>=4.5,r['target'])
unittest.main()
