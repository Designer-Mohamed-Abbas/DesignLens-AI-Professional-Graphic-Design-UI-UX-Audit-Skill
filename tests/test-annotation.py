import sys, json, math, pathlib, unittest, tempfile
ROOT=pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0,str(ROOT/'scripts'))
from annotate_design import annotate, layout
from PIL import Image
def data(boxes): return {'findings':[dict(id=f'DL-{i+1:03}',severity='Major',bbox=b) for i,b in enumerate(boxes)]}
class T(unittest.TestCase):
    def check(self,boxes,W,H,r=11):
        c=layout(boxes,W,H,r)
        for i,a in enumerate(c):
            self.assertTrue(r<=a[0]<=W-r and r<=a[1]<=H-r)
            for b in c[i+1:]: self.assertGreater(math.dist(a,b),2*r)
    def test_identical_and_corner_boxes(self):
        self.check([(100,100,200,150)]*25,800,800); self.check([(0,0,799,799),(0,0,10,10),(790,790,799,799)],800,800)
    def test_too_crowded_is_an_error(self):
        with self.assertRaises(ValueError): layout([(0,0,20,20)]*50,60,60,11)
    def test_quality(self):
        with tempfile.TemporaryDirectory() as t:
            src=pathlib.Path(t)/'a.png'; out=pathlib.Path(t)/'b.png'
            Image.new('RGBA',(400,300),(10,20,30,0)).save(src)
            annotate(src,data([[.4,.4,.2,.2]]),out); im=Image.open(out)
            self.assertEqual((im.mode,im.size),('RGBA',(400,300))); self.assertEqual(im.getpixel((5,295)),(10,20,30,0))
            with self.assertRaises(ValueError): annotate(src,data([]),pathlib.Path(t)/'b.jpg')
unittest.main()
