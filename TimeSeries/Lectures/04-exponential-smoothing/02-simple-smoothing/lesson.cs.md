# 4.2 Simple exponential smoothing

**Question.** Must we keep the whole past to average it?

**You need:** 4.1. **You get:** the recursion, which needs one number of memory.

## The idea

No. The weighted sum of 4.1 can be updated one step at a time. Keep one number, the **level**:

$$\ell_t = \alpha y_t + (1-\alpha)\,\ell_{t-1} = \ell_{t-1} + \alpha\,(y_t - \ell_{t-1}) \tag{1}$$
$$\hat y_{T+h} = \ell_T \tag{2}$$

Read the second form of (1): the new level is the old one, corrected by a fraction $\alpha$ of the **surprise**. Unrolling the recursion gives back the geometric weights.

The forecast (2) is **flat** for every horizon: this method knows about a level, nothing else. The start $\ell_0$ is a choice; here $\ell_0 = y_1$, and its influence fades like $(1-\alpha)^t$.

## The picture

A **simulated** level that drifts, seen through noise. The grey dashes are the true level.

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
NewFigure(9, 4.5); Plot(t, y, Gray, 0.6, "o", "observed", 3); Plot(t, truth, Black, 1, "--", "true level");
Plot(t, ExponentialSmoothing.Ses<double>(y, 0.05, 1).Fitted, Blue, 2, label: "alpha 0.05");
Plot(t, ExponentialSmoothing.Ses<double>(y, 0.8, 1).Fitted, Orange, 1, label: "alpha 0.8");
Legend("upper left"); XLabel("t"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
static void Run<T>(params string[] alphas) where T : IFloatingPointIeee754<T>
{
    T[] v = Column<T>("level.csv", 1);
    foreach (var text in alphas)
    {
        var fit = ExponentialSmoothing.Ses<T>(v, T.Parse(text, CultureInfo.InvariantCulture), 3);
        Console.WriteLine($"{typeof(T).Name,-9} alpha {text}: level {double.CreateChecked(fit.Level):0.000}, one-step RMSE {Math.Sqrt(double.CreateChecked(fit.Sse) / (v.Length - 1)):0.000}, " +
            $"forecasts {string.Join(" ", fit.Forecast.Select(f => double.CreateChecked(f).ToString("0.00")))}");
    }
}
Run<double>("0.05", "0.3", "0.8");
Run<float>("0.3"); Run<Decimal64>("0.3");
```

```text
Double    alpha 0.05: level 57.657, one-step RMSE 4.104, forecasts 57.66 57.66 57.66
Double    alpha 0.3: level 59.975, one-step RMSE 3.603, forecasts 59.98 59.98 59.98
Double    alpha 0.8: level 61.394, one-step RMSE 4.008, forecasts 61.39 61.39 61.39
Single    alpha 0.3: level 59.975, one-step RMSE 3.603, forecasts 59.98 59.98 59.98
Decimal64 alpha 0.3: level 59.975, one-step RMSE 3.603, forecasts 59.98 59.98 59.98
```

## Check

The recursion must equal the explicit weighted sum, start included.

```ndsharp
int n = y.Length; double a = 0.3;
double sum = Math.Pow(1 - a, n - 1) * y[0] + Enumerable.Range(0, n - 1).Sum(j => a * Math.Pow(1 - a, j) * y[n - 1 - j]);
Check(Abs(sum - ExponentialSmoothing.Ses<double>(y, a, 1).Level) < 1e-9, "same level");
Console.WriteLine($"level as a sum: {sum:0.000}");
```

```text
level as a sum: 59.975
```

### Answer

No: one number, the level, is enough. With $\alpha=0.3$ it is 59.975, the same from the recursion, from the explicit sum and in `Decimal64`. The one-step RMSE is 3.60, better than with 0.05 (4.10) or 0.8 (4.01).

## Limits

A flat forecast lags behind a trend for ever. And $\alpha$ was picked by hand here.

## Exercises

1. What happens with $\alpha\to0$?
2. A value is wildly wrong. How long does it affect the level?

### Solutions

1. The level never moves from its start.
2. For ever in principle, but its weight shrinks by $1-\alpha$ each step.

## Summary

- One number of memory, corrected by part of each surprise.
- The forecast is flat.
