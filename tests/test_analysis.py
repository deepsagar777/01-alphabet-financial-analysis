import unittest
from analysis import load_data, calculate, cagr


class FinancialTests(unittest.TestCase):
    def setUp(self):
        self.rows = calculate(load_data())

    def test_years(self):
        self.assertEqual([r['year'] for r in self.rows], list(range(2018, 2024)))

    def test_first_growth_missing(self):
        self.assertIsNone(self.rows[0]['revenue_growth_pct'])

    def test_2023_free_cash_flow(self):
        self.assertEqual(self.rows[-1]['free_cash_flow'], 69495)

    def test_margin(self):
        self.assertAlmostEqual(self.rows[-1]['operating_margin_pct'], 100*84293/307394)

    def test_growth(self):
        self.assertAlmostEqual(self.rows[-1]['revenue_growth_pct'], 100*(307394/282836-1))

    def test_cagr(self):
        self.assertAlmostEqual(cagr(100, 121, 2), 10)

    def test_invalid_cagr(self):
        with self.assertRaises(ValueError):
            cagr(0, 100, 5)


if __name__ == '__main__':
    unittest.main()
