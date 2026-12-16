# Statistical methods

## Growth and dispersion

Year-on-year growth = 100 × (current quarter revenue / prior-year equivalent quarter revenue − 1). For Q1 2023: 100 × (69,787 / 68,011 − 1) = 2.611342%.

The unweighted mean of the five quarterly growth rates is 9.0483%; the median is 6.1028%; sample standard deviation is 8.9669 percentage points, using denominator n−1. The mean is not annual revenue growth, and the standard deviation is not an estimate of future stock-price volatility.

## Binary target events

A miss is defined as growth strictly below the hypothetical 5% threshold. Two of five observations qualify. The observed proportion is 40%.

Under an independent and identically distributed Bernoulli model, the nominal 95% Wilson score interval for k=2, n=5 is 11.76% to 76.93%. The formula uses p=k/n, z=1.959964, denominator d=1+z²/n, center (p+z²/(2n))/d, half-width z×sqrt(p(1−p)/n+z²/(4n²))/d.

The interval is an illustration of small-sample uncertainty; the five chronological observations may be dependent and their probabilities may change. Therefore the interval is not a calibrated estimate of Alphabet's future miss probability.

## Conditional scenario calculation

If four future quarters are independent with a common assumed miss probability p, the number of misses X has a binomial distribution. P(X≥2)=1−(1−p)^4−4p(1−p)^3. For p=0.4 the result is 0.5248. The scenario grid also uses p=0.2 and p=0.6. None is an estimated forecast; dependence and changing probabilities invalidate this model.

## Verification

Run python analysis.py, followed by python -m unittest -v in this folder. Nine tests were executed locally. The code uses only the Python standard library.
