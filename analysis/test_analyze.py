import unittest
from analyze import amplifier, regulator, parallel

class ModelTests(unittest.TestCase):
    def test_parallel(self): self.assertAlmostEqual(parallel(1000,1000),500)
    def test_bias(self):
        a=amplifier(); self.assertAlmostEqual(a['vb']-a['ve'],.7); self.assertGreater(a['vc'],a['ve']); self.assertLess(a['av'],0)
        self.assertLess(abs(a['vb']-2.33),.1)
        self.assertLess(abs(a['vc']-6.41),.1)
    def test_regulation_budget(self):
        a=amplifier(); r=regulator(a['iamp']); self.assertGreater(r['rlmin'],r['rlmin_alone']); self.assertGreater(r['iz470'],r['izmin']); self.assertLess(r['pzmax'],1); self.assertLess(r['prmax'],2)
    def test_load_boundary(self):
        a=amplifier(); r=regulator(a['iamp']); self.assertAlmostEqual(r['imin']-a['iamp']-10/r['rlmin'],r['izmin'])
