import unittest
from agora.population import Population
from agora.labour import Labour
from agora.production import Production
from agora.simulation import AnnualState
class AccountingTests(unittest.TestCase):
    def test_population(self):
        self.assertEqual(Population(100,60).advance(2,3,-4,-2),Population(95,58))
    def test_invalid_population(self):
        with self.assertRaises(ValueError): Population(10,11)
    def test_commuting(self):
        self.assertEqual(Labour(40,5,12,8,80000).jobs,44)
    def test_invalid_commuting(self):
        with self.assertRaises(ValueError): Labour(40,5,0,41,0)
    def test_zero_denominators(self):
        self.assertIsNone(Labour(0,0,0,0,0).unemployment_rate)
        self.assertIsNone(Production(0,0,0).productivity(0))
    def test_annual_step(self):
        l=Labour(40,5,12,8,80000)
        p=Production(4000000,5000000,2500000)
        s=AnnualState(2024,"synthetic",Population(100,60),l,p)
        t=s.advance(2,3,-4,-2,l,p)
        self.assertEqual(t.year,2025)
        self.assertEqual(t.population.residents,95)
        self.assertEqual(t.indicators()["real_gva_per_hour"],50)
        self.assertEqual(t.indicators()["compensation_share"],0.5)
