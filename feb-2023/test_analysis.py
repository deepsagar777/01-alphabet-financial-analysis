import unittest
from analysis import read_rows, calculate

class SegmentTests(unittest.TestCase):
    def setUp(self):
        self.rows = read_rows()
        self.metrics = calculate(self.rows)

    def test_cutoff(self):
        self.assertEqual([r["year"] for r in self.rows], [2020,2021,2022])

    def test_revenue_totals(self):
        for r in self.rows:
            self.assertEqual(sum(r[k] for k in ("services","cloud","other","hedging")), r["total"])

    def test_income_totals(self):
        for r in self.rows:
            self.assertEqual(sum(r[k] for k in ("servicesProfit","cloudProfit","otherProfit","corporate")), r["profit"])

    def test_first_growth_missing(self):
        self.assertIsNone(self.metrics[0]["cloud_growth_pct"])

    def test_cloud_growth(self):
        self.assertAlmostEqual(self.metrics[-1]["cloud_growth_pct"], 100*7074/19206)

    def test_cloud_loss_margin(self):
        self.assertAlmostEqual(self.metrics[-1]["cloud_margin_pct"], -100*2968/26280)

    def test_growth_contribution(self):
        self.assertAlmostEqual(self.metrics[-1]["cloud_contribution_pct"], 100*7074/25199)

    def test_invalid_input(self):
        self.rows[0]["cloud"] += 1
        with self.assertRaises(ValueError):
            calculate(self.rows)

if __name__ == "__main__":
    unittest.main()
