import unittest
from analysis import read_data, analyze, bridge


class CostTests(unittest.TestCase):
    def setUp(self):
        self.rows = read_data()
        self.results = analyze(self.rows)

    def test_total_cost(self):
        self.assertEqual(self.results[-1]['total_costs'], 207994)

    def test_operating_margin(self):
        self.assertAlmostEqual(self.results[-1]['operating_margin_pct'], 100*74842/282836)

    def test_rd_ratio(self):
        self.assertAlmostEqual(self.results[-1]['rd_share_pct'], 100*39500/282836)

    def test_bridge(self):
        self.assertEqual(sum(bridge(self.rows[1], self.rows[2]).values()), -3872)

    def test_bad_income(self):
        self.rows[-1]['operating_income'] += 1
        with self.assertRaises(ValueError):
            analyze(self.rows)

    def test_bad_year(self):
        self.rows[-1]['year'] = 2023
        with self.assertRaises(ValueError):
            analyze(self.rows)


if __name__ == '__main__':
    unittest.main()
