import unittest
from agora.households import HouseholdIncome
from agora.municipal_finance import MunicipalFinance
class IncomeFinanceTests(unittest.TestCase):
    def test_income(self):
        h=HouseholdIncome(100,20,-5,30,25,10,-2)
        self.assertEqual(h.primary_income,115)
        self.assertEqual(h.disposable_income,108)
        self.assertIsNone(h.per_resident(0))
    def test_finance(self):
        m=MunicipalFinance(2023,100,10,20,30,40,170,-5,15,25,200)
        self.assertEqual(m.annual_margin,25)
        self.assertEqual(m.result_before_other_items,10)
        self.assertEqual(m.simplified_financing_balance,0)
        self.assertEqual(m.regime,"post_sote")
