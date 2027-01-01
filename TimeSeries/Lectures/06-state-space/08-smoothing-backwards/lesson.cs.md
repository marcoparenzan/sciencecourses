# 6.8 Smoothing backwards

**Question.** Knowing what came after, what was the level back then?

**You need:** 6.6, 6.3. **You get:** the best estimate of the past, using everything.

## The idea

The filter estimates $x_t$ from $y_1..y_t$. A **smoother** uses all $n$ values. Rauch, Tung and Striebel (1965) do it in a backward pass over the stored filter results:

$$C_t = P_{t|t}F^\top P_{t+1|t}^{-1} \tag{1}$$
$$x_{t|n} = x_{t|t} + C_t\,(x_{t+1|n} - x_{t+1|t}) \tag{2}$$
$$P_{t|n} = P_{t|t} + C_t\,(P_{t+1|n}-P_{t+1|t})\,C_t^\top \tag{3}$$

The smoothed variance is never larger than the filtered one, and the curve no longer lags behind.

It reads the future, so it is a tool to **describe** and to repair gaps in old data, never to forecast or to test a forecast.

## The picture

Filtered and smoothed level, with the same gap as 6.6.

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
for (int i = 100; i < 130; i++) y[i] = double.NaN;
var filtered = KalmanFilter.LocalLevel<double>(1, 9, y[0], 400).Filter(y).FilteredFirstState;
var smooth = KalmanFilter.LocalLevel<double>(1, 9, y[0], 400).Smooth(y);
double[] level = smooth.States.Select(s => s[0]).ToArray();
NewFigure(9, 4.5); Plot(t[60..180], truth[60..180], Black, 1.5, label: "true"); Plot(t[60..180], filtered[60..180], Orange, 1.5, label: "filtered");
Plot(t[60..180], level[60..180], Blue, 2, label: "smoothed"); Legend("upper left"); XLabel("t"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
double Rms(double[] e, int from, int to) => Math.Sqrt(Enumerable.Range(from, to - from).Average(i => Math.Pow(e[i] - truth[i], 2)));
Console.WriteLine($"all samples: filtered {Rms(filtered, 0, 300):0.00}, smoothed {Rms(level, 0, 300):0.00}");
Console.WriteLine($"in the gap:  filtered {Rms(filtered, 100, 130):0.00}, smoothed {Rms(level, 100, 130):0.00}");
Console.WriteLine($"variance at t=115: smoothed {smooth.FirstStateVariance[115]:0.00}");
```

```text
all samples: filtered 1.89, smoothed 1.76
in the gap:  filtered 3.71, smoothed 4.06
variance at t=115: smoothed 9.01
```

## Check

At the last instant smoother and filter coincide: there is no future left.

```ndsharp
Check(Abs(level[^1] - filtered[^1]) < 1e-9, "same at the end");
Console.WriteLine($"{level[^1]:0.000}");
```

```text
59.862
```

### Answer

Over all samples the error drops from 1.89 (filtered) to 1.76 (smoothed), and in the middle of the gap the variance is 9.0, about half of the filtered one. Inside **this** gap, though, the smoothed curve is worse, 4.06 against 3.71: it joins the two ends, and this particular path wandered elsewhere. Smoothing is better on average, not in every case.

## Limits

It must not feed a backtest. And it is only as good as the model and its variances.

## Exercises

1. In a long gap of a random walk, what shape has the smoothed mean?
2. Where is the smoothed variance in the gap largest?

### Solutions

1. A straight line between the two ends.
2. In the middle of the gap.

## Summary

- A backward pass uses the whole series.
- Smaller errors, no lag, and only for the past.
