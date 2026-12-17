import unittest
from experiment import run
class ExperimentTest(unittest.TestCase):
    def test_reproducible(self): self.assertEqual(run(),run())
    def test_routing_does_not_change_baseline(self): self.assertEqual(run(routing_error=0)['general'],run(routing_error=.5)['general'])
    def test_bad_routing_hurts_specialist(self): self.assertLess(run(routing_error=.5)['specialist']['success_rate'],run(routing_error=0)['specialist']['success_rate'])
    def test_fallback_cost(self): self.assertGreater(run()['cascade']['cost_per_success'],run()['specialist']['cost_per_success'])
