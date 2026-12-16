import unittest
from analysis import load, trend, predict, backtest, scores

class ForecastTests(unittest.TestCase):
    def test_exact_line(self):
        self.assertEqual(trend([2,5,8,11]),(2,3))
    def test_constant(self):
        self.assertEqual(trend([7,7,7]),(7,0))
    def test_short_trend(self):
        with self.assertRaises(ValueError): trend([1])
    def test_short_history(self):
        with self.assertRaises(ValueError): predict([1,2,3])
    def test_baselines(self):
        self.assertEqual(predict([1,2,3,4]),{'last':4,'seasonal':1,'linear':5})
    def test_data(self):
        self.assertEqual(len(load()),14)
        self.assertEqual(sum(v for _,v in load()[:4]),182527)
        self.assertEqual(sum(v for _,v in load()[4:8]),257637)
        self.assertEqual(sum(v for _,v in load()[8:12]),282836)
    def test_holdout(self):
        r=backtest(load()); self.assertEqual(len(r),6)
        self.assertEqual(r[0]['quarter'],'2022Q1')
        self.assertEqual(r[-1]['quarter'],'2023Q2')
    def test_no_future_leakage(self):
        rows=load(); first=backtest(rows)[0]; rows[8]=(rows[8][0],999999)
        changed=backtest(rows)[0]
        for m in ('last','seasonal','linear'): self.assertEqual(first[m],changed[m])
    def test_scores(self):
        self.assertEqual(scores([{'actual':4,'m':6},{'actual':6,'m':4}],'m'),{'mae':2,'rmse':2,'bias':0})

if __name__ == '__main__': unittest.main()
