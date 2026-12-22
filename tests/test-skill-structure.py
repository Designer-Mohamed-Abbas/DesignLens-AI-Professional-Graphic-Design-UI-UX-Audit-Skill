import sys, json, pathlib, unittest
ROOT=pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0,str(ROOT/'scripts'))
from validate import validate_skill
class T(unittest.TestCase):
    def test_skill(self): self.assertEqual(validate_skill(ROOT),[])
    def test_every_cited_url_is_registered(self):
        urls={v['url'] for v in json.loads((ROOT/'references/sources.json').read_text()).values()}
        for p in (ROOT/'references').glob('*.md'):
            for line in p.read_text().splitlines():
                if line.startswith('- **Source URL:**'):
                    u=line.split('** ')[1]; self.assertTrue(u=='none' or u in urls,u)
    def test_principle_fields(self):
        for p in (ROOT/'references').glob('*.md'):
            for block in p.read_text().split('\n## ')[1:]:
                if '**Definition:**' in block: self.assertEqual(block.count('- **'),9,p.name)
unittest.main()
