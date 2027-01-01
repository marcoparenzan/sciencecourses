# Time series, one forecast at a time: course plan

From the ideas behind a series to forecasting it with a stated uncertainty. One question runs through every lesson: **does this method beat a simpler one, on data it has not seen?**

**108 lessons in 12 parts**, numbered part.chapter. Every chapter is one lesson: one notebook that can be published as a single lecture.

Status (2027-01-01): **all 108 lessons are written and run** in C# and PySharp. None has been reviewed by a person. The course is published (first 92 lessons, then parts 11 and 12 and lessons 8.9, 8.10, 9.12, both on 2027-01-01) at <https://sciencecourses.marcoparenzan.it/time-series>.

## The ideas that run through the course

| Idea | What the reader sees | Where |
|---|---|---|
| Theory before code | Each part opens with its ideas; part 1 gives them for the whole course | 1, then the first lesson of each part |
| The number type is a choice | Methods are written once with generic math and run in binary and decimal types | 1.8, then every C# lesson |
| A forecast is judged on the future | Every comparison uses rolling origins | 2, then everywhere |
| Simple first | A model is kept only if it beats a reference forecast | 2, then everywhere |
| The past only | Preprocessing and fitting are redone at each origin | 2.8, then everywhere |
| The models are one family | Smoothing, ARIMA and the Kalman filter give the same forecasts in known cases | 4, 6, 7 |
| A number without a spread is half an answer | Intervals and their measured coverage | 10 |

## How a lesson is built

1. **Question.** One concrete question, answerable at the end.
2. **You need / You get.**
3. **The picture.** The series and what goes wrong or right, before any formula.
4. **Equations.** Numbered; they lead, the code follows.
5. **Compute.**
6. **Check.** A second, independent way to the same result, with the answer to the question.
7. **Limits.**
8. **Exercises**, with solutions.
9. **Summary.**

Conventions: a series is y_1 … y_n; the forecast of y_{T+h} made at T is ŷ_{T+h|T}; m is the season length; h the horizon. One colour per method in every figure: data grey, mean green, naive orange, seasonal naive blue, result black.

Languages: **C#** (written first, on `MathemaSharp.TimeSeries`, with generic methods `where T : IFloatingPointIeee754<T>` visible in the cells, also run in `Decimal32` and `Decimal64`) and **PySharp** (the same formulas written on NumPy, so the two check each other). MatSharp is not planned for now.

Data: simulated series with a declared recipe and seed, stored as CSV next to the lesson, so both languages read the same numbers. The recipe is in `data/`. Real series only if their licence allows republishing; none so far.

## Parts

### 1. Ideas and tools (13)

Theory: **1.1** What makes data a time series · **1.2** Four questions: forecast, outliers, correlation, decomposition · **1.3** Trend, season, noise · **1.4** White noise and random walk · **1.5** Correlation · **1.6** What is an outlier · **1.7** What a forecast is · **1.8** Numbers and generic math

Why: **1.9** From a question to a KPI: why we analyse a series

Handling data: 1.10 Time stamps, regular and irregular sampling · 1.11 Missing samples · 1.12 Resampling and aggregation · 1.13 Transforms: log and Box-Cox

### 2. Forecasting and judging a forecast (9)

2.1 The last value · 2.2 Mean and drift · 2.3 The same day last week · 2.4 MAE and RMSE · 2.5 Percentage and scaled errors · 2.6 Training and test · **2.7 Testing on days the model has not seen (pilot)** · 2.8 Leakage: using the future by mistake · 2.9 Horizon, gap and retraining

### 3. Memory and autoregression (9)

3.1 Lags · 3.2 Autocorrelation · 3.3 White noise and the Ljung-Box test · 3.4 Stationarity · 3.5 Differencing · 3.6 The random walk · 3.7 Autoregression · 3.8 Yule-Walker and Levinson-Durbin · 3.9 Partial autocorrelation and the choice of the order

### 4. Exponential smoothing (9)

4.1 Weights that fade · 4.2 Simple smoothing · 4.3 Choosing alpha · 4.4 Holt: a level and a slope · 4.5 Damped trend · 4.6 Holt-Winters, additive · 4.7 Multiplicative seasons · 4.8 The ETS family · 4.9 Smoothing against the reference forecasts

### 5. Decomposition (7)

5.1 Moving averages · 5.2 Classical decomposition · 5.3 Local regression (LOESS) · 5.4 STL · 5.5 Robust STL and outliers · 5.6 Forecasting the parts · 5.7 Several seasons and Fourier terms

### 6. State space and the Kalman filter (8)

6.1 Hidden state and measurement · 6.2 The local level · 6.3 The Kalman filter · 6.4 Steady state: the link with smoothing · 6.5 Local linear trend · 6.6 Missing data · 6.7 Likelihood and the choice of the variances · 6.8 Smoothing backwards

Related: lesson 22.6 of the linear algebra course shows the filter as a projection.

### 7. ARIMA (10)

7.1 Moving average processes · 7.2 ARMA · 7.3 Stationarity and invertibility · 7.4 ARIMA · 7.5 Estimation by Hannan-Rissanen · 7.6 Maximum likelihood · 7.7 Residual diagnostics · 7.8 Choosing the order · 7.9 Seasonal ARIMA · 7.10 SES is ARIMA(0,1,1)

### 8. Volatility and several series (10)

8.1 Variance that changes · 8.2 ARCH · 8.3 GARCH · 8.4 Forecasting the variance · 8.5 Two series together: cross-correlation · 8.6 Spurious regression · 8.7 VAR · 8.8 Regression with external variables · 8.9 Cointegration · 8.10 Error correction

### 9. Anomalies and alarms (12)

Built on the scenarios of [SignalLab](https://github.com/marcoparenzan/SignalLab): a photovoltaic plant, a production line, a building.

9.1 What you did not expect: residuals from a model · 9.2 Rolling z-score · 9.3 Median, MAD and a frozen baseline · 9.4 Seasonal score · 9.5 CUSUM · 9.6 Hysteresis: one alarm per episode · 9.7 Precision and recall of events · 9.8 Anomalies from forecast errors · 9.9 A production line: three faults, three tools · 9.10 From alarms to KPIs: downtime and OEE · 9.11 A photovoltaic plant, end to end · 9.12 EWMA: a chart for small drifts

### 10. Uncertainty (8)

10.1 Why one number is not enough · 10.2 Intervals from normal errors · 10.3 Intervals that grow with the horizon · 10.4 Bootstrap of residuals · 10.5 Quantiles and pinball loss · 10.6 Coverage · 10.7 Conformal intervals · 10.8 Deciding with a forecast: the cost of being wrong

### 11. The frequency domain (7)

11.1 A series as a sum of waves · 11.2 The periodogram · 11.3 Aliasing and leakage · 11.4 Is the peak real? · 11.5 The spectrum of a process · 11.6 Estimating the spectrum · 11.7 What filters do

### 12. Inputs and interventions (6)

12.1 Step, pulse, fade · 12.2 Estimating the effect of an event · 12.3 Four kinds of outliers · 12.4 Finding them all · 12.5 Prewhitening · 12.6 Transfer function models and leading indicators

### Not covered

Long memory and fractional differencing, threshold and other nonlinear models, VARMA and Johansen's method, Bayesian estimation, the effect of aggregation on a model.

### Second release (not planned lesson by lesson)

Lag features and trees, LSTM, Transformers, pre-trained models. The library has theory pages for these and no implementation.

## What the suite needed

| Need | For | State (2027-01-01) |
|---|---|---|
| `MathemaSharp.TimeSeries` in the C# notebook kernel | every C# lesson | done: `NDSharp.JupyterSharp.Kernel` 0.1.0-net11-preview.11, on the local and public feeds |
| Correlation, stationarity tests, Box-Cox, multiplicative Holt-Winters, Kalman smoother, exact likelihood ARIMA, order selection, seasonal ARIMA, prediction intervals | 1.13, 3, 4, 6, 7, 8, 10 | done: `MathemaSharp.TimeSeries` 0.3.0-net11-preview.5, packed to the local feed |
| Periodogram and spectra, regression with ARMA errors, typed outliers, transfer function, cointegration, EWMA chart | 8.9, 8.10, 9.12, 11, 12 | done: `MathemaSharp.TimeSeries` 0.3.0-net11-preview.6, on the local and public feeds |

## Still to do

1. Review of the lessons by a person.
2. Second release: machine learning methods.
