# 7.10 Exponential smoothing is an ARIMA

**Question.** Smoothing, the Kalman filter and ARIMA gave similar forecasts. Is it chance?

**You need:** 7.4, 4.2, 6.4. **You get:** the bridge between parts 4, 6 and 7.

## The idea

No. Take simple smoothing, $\ell_t = \ell_{t-1} + \alpha e_t$ and $y_t = \ell_{t-1}+e_t$. Difference the second:

$$y_t - y_{t-1} = (\ell_{t-1}-\ell_{t-2}) + e_t - e_{t-1} = e_t + (\alpha-1)\,e_{t-1} \tag{1}$$

So **SES is ARIMA(0,1,1)** with $\theta = \alpha - 1$. With 6.4 we now have three views of one model:

| View | Parameter |
|---|---|
| exponential smoothing | $\alpha$ |
| ARIMA(0,1,1) | $\theta = \alpha-1$ |
| local level, Kalman | $Q/R$, with $\alpha$ the steady gain |

Holt is ARIMA(0,2,2); the additive Holt-Winters has an ARIMA form too. Multiplicative methods have none.

## The picture

The three one-step forecasts on the series of part 6.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

// Bars for a correlogram, with the approximate 95 % band of white noise.
static void Correlogram(int rows, int cols, int index, double[] values, int n, string title)
{
    var k = Arange(values.Length - 1).Map(i => i + 1);
    var band = 1.96 / Math.Sqrt(n);
    Subplot(rows, cols, index); Bar(k, values[1..], color: Blue, width: 0.5); Plot(k, k.Map(_ => band), Gray, 1, "--"); Plot(k, k.Map(_ => -band), Gray, 1, "--"); YLim(-0.6, 1); Title(title);
}

double[] y = Column<double>("level.csv", 1);
double alpha = ExponentialSmoothing.FitSesAlpha<double>(y);
var ses = ExponentialSmoothing.Ses<double>(y, alpha, 1);
var arima = ArimaEstimation.Fit<double>(y, 0, 1, 1);
var kalman = KalmanFilter.LocalLevel<double>(1.09, 9.21, y[0], 400).Filter(y);
double[] e = arima.Model.Residuals(y);
double[] fromArima = new double[300];
for (int t = 1; t < 300; t++) fromArima[t] = y[t] - e[t - 1];
double[] x = Arange(60).Map(i => i + 100);
NewFigure(9, 4.5); Plot(x, y[100..160], Gray, 1, "o", "data", 3); Plot(x, ses.Fitted[100..160], Blue, 3, label: "SES");
Plot(x, fromArima[100..160], Orange, 1.5, label: "ARIMA(0,1,1)"); Plot(x, kalman.Predictions[100..160], Black, 1, "--", "Kalman"); Legend("upper right"); XLabel("t"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
Console.WriteLine($"SES alpha            {alpha:0.000}");
Console.WriteLine($"ARIMA theta + 1      {arima.Model.Theta[0] + 1:0.000}");
Console.WriteLine($"Kalman steady gain   {KalmanFilter.LocalLevelSteadyStateGain<double>(1.09, 9.21):0.000}");
```

```text
SES alpha            0.288
ARIMA theta + 1      0.290
Kalman steady gain   0.290
```

## Check

With $\theta=\alpha-1$ imposed, SES and ARIMA give the same forecasts, to rounding, once the start is forgotten. In `Decimal64` too.

```ndsharp
static void Same<T>() where T : IFloatingPointIeee754<T>
{
    T[] y = Column<T>("level.csv", 1);
    T alpha = T.Parse("0.3", CultureInfo.InvariantCulture);
    var ses = ExponentialSmoothing.Ses<T>(y, alpha, 1);
    var model = new ArimaModel<T>(0, 1, 1, T.Zero, [], [alpha - T.One], T.One);
    double a = double.CreateChecked(ses.Forecast[0]), b = double.CreateChecked(model.Forecast(y, 1)[0]);
    Console.WriteLine($"{typeof(T).Name,-9} next value: SES {a:0.0000}, ARIMA {b:0.0000}");
    Check(Abs(a - b) < 1e-4, "same forecast");
}
Same<double>(); Same<Decimal64>();
```

```text
Double    next value: SES 59.9750, ARIMA 59.9750
Decimal64 next value: SES 59.9750, ARIMA 59.9750
```

### Answer

No: it is one model. The fitted $\alpha$ of smoothing is 0.288, ARIMA(0,1,1) gives $\theta+1=0.290$, and the steady gain of the filter with the variances of 6.7 is 0.290. With $\theta=\alpha-1$ imposed the next value is 59.9750 both ways.

## Limits

Equal forecasts do not mean equal intervals when the methods estimate their variances differently. $\theta$ between −1 and 0 corresponds to $\alpha$ between 0 and 1; ARIMA also allows values outside that range.

## Exercises

1. Which $\alpha$ is the random walk?
2. Which state space variances give $\alpha=1$?

### Solutions

1. $\alpha=1$.
2. $R=0$.

## Summary

- SES = ARIMA(0,1,1) = steady Kalman filter.
- One idea, three languages.
