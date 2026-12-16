import unittest
from analysis import growth, read_growth, wilson, probability_at_least_two

class StatisticsTests(unittest.TestCase):
    def test_growth(self):
        self.assertAlmostEqual(growth(100,105),5)
    def test_invalid_revenue(self):
        with self.assertRaises(ValueError):
            growth(0,100)
    def test_periods(self):
        self.assertEqual([q for q,_ in read_growth()],['2022Q1','2022Q2','2022Q3','2022Q4','2023Q1'])
    def test_misses(self):
        self.assertEqual(sum(v<5 for _,v in read_growth()),2)
    def test_interval(self):
        lo,hi = wilson(2,5)
        self.assertAlmostEqual(lo,0.11762077423264783)
        self.assertAlmostEqual(hi,0.769275718723987)
    def test_invalid_counts(self):
        with self.assertRaises(ValueError):
            wilson(6,5)
    def test_binomial(self):
        self.assertAlmostEqual(probability_at_least_two(.4),.5248)
    def test_boundaries(self):
        self.assertEqual(probability_at_least_two(0),0)
        self.assertEqual(probability_at_least_two(1),1)
    def test_invalid_probability(self):
        with self.assertRaises(ValueError):
            probability_at_least_two(1.1)

if __name__ == '__main__':
    unittest.main()
