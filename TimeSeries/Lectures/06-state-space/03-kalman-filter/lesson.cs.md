# 6.3 The Kalman filter

**Question.** How are a prediction and a measurement combined, and how sure are we afterwards?

**You need:** 6.2. **You get:** predict and update, one step at a time.

## The idea

Kalman (1960). Keep the estimate $x$ and its covariance $P$. At each step:

**Predict** with the model; uncertainty grows:
$$x \leftarrow Fx, \qquad P \leftarrow FPF^\top + Q \tag{1}$$

**Update** with the measurement; uncertainty shrinks:
$$S = HPH^\top + R, \quad K = PH^\top S^{-1}, \quad x \leftarrow x + K(y - Hx), \quad P \leftarrow (I-KH)P \tag{2}$$

$y-Hx$ is the **innovation**, the surprise. The **gain** $K$ is the share of it that is believed: prediction uncertainty against measurement noise. With one state, $K = P/(P+R)$.

For a linear model with Gaussian noise this is exactly the conditional distribution of the state: no method does better.

## The picture

The filtered level with its 95 % band, and the gain in time.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] y = Column<double>("level.csv", 1), t = Arange(60);
var filter = KalmanFilter.LocalLevel<double>(1, 9, 30, 400);
double[] estimate = new double[60], spread = new double[60], gain = new double[60];
for (int i = 0; i < 60; i++)
{
    filter.Predict(); filter.Update(y[i]);
    estimate[i] = filter.State[0]; spread[i] = 1.96 * Math.Sqrt(filter.Covariance[0, 0]); gain[i] = filter.Gain[0];
}
NewFigure(9, 6);
Subplot(2, 1, 1); FillBetween(t, estimate.Map(spread, (a, b) => a - b), estimate.Map(spread, (a, b) => a + b), Blue, 0.25); Plot(t, estimate, Blue, 2); Plot(t, y[..60], Gray, 1, "o", markerSize: 4); Title("filtered level");
Subplot(2, 1, 2); Plot(t, gain, Orange, 2, "o-", markerSize: 3); Title("gain K"); XLabel("t");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

The filter for one state, written generically.

```ndsharp
static void Steps<T>(int count) where T : IFloatingPointIeee754<T>
{
    T[] y = Column<T>("level.csv", 1);
    T x = T.CreateChecked(30), p = T.CreateChecked(400), q = T.One, r = T.CreateChecked(9);
    Console.WriteLine($"{typeof(T).Name}: t, predicted variance, gain, filtered level");
    for (int t = 0; t < count; t++)
    {
        p += q;
        T k = p / (p + r);
        x += k * (y[t] - x);
        T before = p;
        p *= T.One - k;
        Console.WriteLine($"{t,3} {double.CreateChecked(before),8:0.00} {double.CreateChecked(k),6:0.000} {double.CreateChecked(x),8:0.00}");
    }
}
Steps<double>(6); Steps<Decimal64>(2);
```

```text
Double: t, predicted variance, gain, filtered level
  0   401.00  0.978    48.62
  1     9.80  0.521    49.05
  2     5.69  0.387    49.70
  3     4.49  0.333    51.50
  4     3.99  0.307    51.42
  5     3.77  0.295    49.95
Decimal64: t, predicted variance, gain, filtered level
  0   401.00  0.978    48.62
  1     9.80  0.521    49.05
```

## Check

The innovations of a well specified filter are white noise.

```ndsharp
var all = KalmanFilter.LocalLevel<double>(1, 9, 30, 400).Filter(y);
double[] standardised = Enumerable.Range(0, 300).Select(i => (y[i] - all.Predictions[i]) / Math.Sqrt(all.PredictionVariances[i])).ToArray();
var test = SeriesStatistics.LjungBox<double>(standardised[10..], 15);
Console.WriteLine($"standardised innovations: variance {SeriesStatistics.Autocovariance<double>(standardised[10..], 0)[0]:0.00}, Ljung-Box p = {test.PValue:0.000}");
Check(test.PValue > 0.01, "no memory left");
```

```text
standardised innovations: variance 1.05, Ljung-Box p = 0.291
```

### Answer

Predict, then correct by a share $K$ of the surprise. Starting with a vague guess the first gain is 0.978 (believe the data), and after five steps it is near 0.3. The standardised innovations have variance 1.05 and show no memory (Ljung-Box not significant), as they should for a well specified filter.

## Limits

Linear and Gaussian. Curved models need the extended or particle filters, not covered here. The library uses the Joseph form of the covariance update, which stays symmetric in finite precision.

## Exercises

1. What is $K$ when $P\gg R$, and when $P\ll R$?
2. Does the gain depend on the data?

### Solutions

1. Near 1; near 0.
2. No: in this linear Gaussian model $P$ and $K$ depend only on $F, H, Q, R$ and the start.

## Summary

- Predict: uncertainty grows. Update: it shrinks.
- The gain weighs surprise by trust.
