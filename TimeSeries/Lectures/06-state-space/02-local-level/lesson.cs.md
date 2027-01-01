# 6.2 The local level model

**Question.** A level that wanders and is measured badly: what is the best estimate of it now?

**You need:** 6.1. **You get:** the simplest state space model and its forecast.

## The idea

$$\mu_t = \mu_{t-1}+w_t, \qquad y_t = \mu_t + v_t \tag{1}$$

A random walk seen through white noise. Two extremes are familiar: with $R=0$ the state is the measurement and the best forecast is the **naive** one; with $Q=0$ the level is constant and the best estimate is the **mean** of all values.

In between, the estimate must be a weighted average of the past with fading weights. We are about to see that the **Kalman filter** computes the right weights, and that in the long run they are those of exponential smoothing.

Keep the three estimates of the level apart: **predicted** $\mu_{t|t-1}$ (before seeing $y_t$), **filtered** $\mu_{t|t}$ (after), **smoothed** $\mu_{t|n}$ (after seeing everything, 6.8).

## The picture

Naive, mean and filter estimates of the level.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] y = Column<double>("level.csv", 1), truth = Column<double>("level.csv", 2), t = Arange(300);
double[] mean = t.Map(i => y[..((int)i + 1)].Average());
double[] filtered = KalmanFilter.LocalLevel<double>(1, 9, y[0], 10000).Filter(y).FilteredFirstState;
NewFigure(9, 4.5); Plot(t, truth, Black, 2, label: "true level"); Plot(t, y, Gray, 0.6, label: "naive (the data)");
Plot(t, mean, Orange, 1.5, label: "mean so far"); Plot(t, filtered, Blue, 1.5, label: "filtered"); Legend("upper left"); XLabel("t"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
static double Rms<T>(IEnumerable<T> estimate, double[] truth) where T : IFloatingPointIeee754<T> =>
    Math.Sqrt(estimate.Zip(truth, (a, b) => Math.Pow(double.CreateChecked(a) - b, 2)).Average());
Console.WriteLine($"RMS error on the level: naive {Rms<double>(y, truth):0.00}, mean {Rms<double>(mean, truth):0.00}, filtered {Rms<double>(filtered, truth):0.00}");
var dec = KalmanFilter.LocalLevel<Decimal64>(T64("1"), T64("9"), Column<Decimal64>("level.csv", 1)[0], T64("10000")).Filter(Column<Decimal64>("level.csv", 1));
Console.WriteLine($"filtered in Decimal64: {Rms<Decimal64>(dec.FilteredFirstState, truth):0.00}");
static Decimal64 T64(string s) => Decimal64.Parse(s, CultureInfo.InvariantCulture);
```

```text
RMS error on the level: naive 3.01, mean 4.07, filtered 1.59
filtered in Decimal64: 1.59
```

## Check

The two extremes: $R=0$ gives back the data, $Q=0$ gives the running mean.

```ndsharp
double[] naive = KalmanFilter.LocalLevel<double>(1, 0, 0, 1e7).Filter(y).FilteredFirstState;
double[] flat = KalmanFilter.LocalLevel<double>(0, 9, 0, 1e9).Filter(y).FilteredFirstState;
Check(naive.Zip(y).Max(p => Math.Abs(p.First - p.Second)) < 1e-9, "R = 0 is the naive estimate");
Check(Math.Abs(flat[^1] - y.Average()) < 1e-3, "Q = 0 is the mean");
Console.WriteLine($"{flat[^1]:0.000} and {y.Average():0.000}");
```

```text
54.966 and 54.966
```

### Answer

A weighted compromise. The root mean square error on the true level is 3.01 for the naive estimate, 4.07 for the mean of all past values and **1.59** for the filtered level, the same in `double` and `Decimal64`. With $R=0$ the filter gives the data back; with $Q=0$ it ends at 54.966, the mean.

## Limits

Gaussian noise and known variances are assumed. A sudden jump of the level is followed slowly.

## Exercises

1. Why is the mean so poor here?
2. What is the forecast 10 steps ahead?

### Solutions

1. The level wanders, so old values describe a level that is gone.
2. The filtered level now: a random walk has no drift to add.

## Summary

- Walk plus noise.
- Between the naive forecast and the mean.
