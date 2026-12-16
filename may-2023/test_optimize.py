import unittest
from optimize import load_candidates, feasible, solve


class OptimizationTests(unittest.TestCase):
    def setUp(self):
        self.items = load_candidates()

    def test_base(self):
        self.assertEqual(solve(self.items,2000,'base'), ('B+C+E',1700,790,50))

    def test_robust(self):
        self.assertEqual(solve(self.items,2000), ('A+B+D',2000,690,450))

    def test_zero_budget(self):
        self.assertEqual(solve(self.items,0), ('none',0,0,0))

    def test_feasibility(self):
        self.assertTrue(all(r[1] <= 2000 for r in feasible(self.items,2000)))

    def test_all_subsets(self):
        self.assertEqual(len(list(feasible(self.items,3200))),32)

    def test_negative_budget(self):
        with self.assertRaises(ValueError):
            solve(self.items,-1)

    def test_bad_mode(self):
        with self.assertRaises(ValueError):
            solve(self.items,2000,'bad')

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            solve(self.items+self.items,2000)

    def test_no_bad_investment(self):
        self.assertEqual(solve([('X',1,-5,-9)],1), ('none',0,0,0))


if __name__ == '__main__':
    unittest.main()
