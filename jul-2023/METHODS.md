# Methods

## Research design

Compare three one-quarter-ahead forecasts using an expanding window. Start with 2020 Q1–2021 Q4 as training data. Predict 2022 Q1, then append its actual value before predicting 2022 Q2. Continue through 2023 Q2. Six sequential held-out predictions are evaluated. The full 14-quarter series is used only for the illustrative Q3 2023 forecast.

## Models

- Last quarter: y_hat[t] = y[t-1].
- Seasonal naive: y_hat[t] = y[t-4].
- Ordinary least squares trend: y_hat[t] = a + b*t, with b = sum((t-mean(t))*(y-mean(y)))/sum((t-mean(t))^2), and a = mean(y)-b*mean(t). Fit on past observations only.

## Evaluation

MAE = mean(abs(predicted - actual)); RMSE = sqrt(mean((predicted - actual)^2)); bias = mean(predicted - actual). Units are USD millions. Positive bias means overprediction. A smaller MAE or RMSE is better. No random shuffling, future target features, or tuning on the evaluation rows.

The last-quarter baseline has MAE 4,602.5 million, versus 8,351.105 million for the linear model. The linear trend's MAE is approximately 81.45% higher. Its systematic overprediction is consistent with a slowdown relative to the earlier trend, but does not establish a causal explanation.

## Limits

This is a retrospective experiment with only six evaluation forecasts. The comparison cannot establish a statistically reliable winner for future periods. Model choice after reviewing these scores needs a fresh holdout. No calibrated prediction intervals are claimed. A future study should compare seasonal regression, longer histories and robust rolling-window models, without selecting on the final test period.
