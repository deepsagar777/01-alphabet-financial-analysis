import unittest
from analysis import read_data, free_cash_flow, scenario

class CashFlowTests(unittest.TestCase):
    def test_source_periods(self):
        self.assertEqual([r['period'] for r in read_data()], ['Q1 2022','Q1 2023'])
    def test_historical_fcf(self):
        self.assertEqual(free_cash_flow(25106,9786),15320)
        self.assertEqual(free_cash_flow(23509,6289),17220)
    def test_negative_capex(self):
        with self.assertRaises(ValueError):
            free_cash_flow(100,-1)
    def test_baseline(self):
        self.assertEqual(scenario(23509,6289,0,0),(17220,2220))
    def test_moderate(self):
        fcf, headroom = scenario(23509,6289,5,1000)
        self.assertAlmostEqual(fcf,15044.55)
        self.assertAlmostEqual(headroom,44.55)
    def test_severe(self):
        fcf, headroom = scenario(23509,6289,10,2000)
        self.assertAlmostEqual(fcf,12869.10)
        self.assertAlmostEqual(headroom,-2130.90)
    def test_invalid_decline(self):
        with self.assertRaises(ValueError):
            scenario(23509,6289,101,0)

if __name__ == '__main__':
    unittest.main()
