import unittest
from experiment002 import run
class Test002(unittest.TestCase):
    def test_reproducible(self): self.assertEqual(run(),run())
    def test_ceiling(self):
        for b in (10,14,20):
            for m in run(budget=b).values(): self.assertLessEqual(m['cost'],b)
    def test_correlation_hurts_fallback(self): self.assertGreater(run(rho=0)['cascade']['success'],run(rho=1)['cascade']['success'])
    def test_overhead_hurts(self): self.assertGreater(run(overhead=.25)['cascade']['success'],run(overhead=3)['cascade']['success'])
    def test_oracle_route(self): self.assertGreater(run()['oracle_route']['success'],run()['random']['success'])
