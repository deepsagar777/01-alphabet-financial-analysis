import unittest
from decimal import Decimal as D
from decision_model import baseline, evaluate, SCENARIOS

class DecisionTests(unittest.TestCase):
    def setUp(self):
        self.row = baseline()
    def test_baseline(self):
        self.assertEqual(evaluate(self.row,*SCENARIOS[0])['operating_income'], D('74842'))
    def test_pilot(self):
        self.assertEqual(evaluate(self.row,*SCENARIOS[1])['profit_change'], D('2165.09'))
    def test_scaled(self):
        self.assertEqual(evaluate(self.row,*SCENARIOS[2])['gross_savings'], D('4372.94'))
    def test_stress(self):
        self.assertEqual(evaluate(self.row,*SCENARIOS[3])['profit_change'], D('1294.58'))
    def test_invalid(self):
        with self.assertRaises(ValueError):
            evaluate(self.row,'bad',-1,0,0,0,0)

if __name__ == '__main__':
    unittest.main()
