# 8.10 Error correction

**Question.** Once two series are tied, how does the tie help to forecast them?

**You need:** 8.9, 8.8. **You get:** a model that forecasts the changes and pulls back to the line.

## The idea

If $y$ and $x$ are cointegrated, there is a model for the **changes** that remembers the level (the representation theorem of Engle and Granger):

$$\Delta y_t = c + \alpha\,\underbrace{(y_{t-1} - a - b\,x_{t-1})}_{u_{t-1}} + \gamma\,\Delta x_t + e_t \tag{1}$$

$\alpha<0$ is the **speed of adjustment**: the share of yesterday's gap closed today. A gap of $u$ shrinks by half in about $\ln 0.5 / \ln(1+\alpha)$ steps.

A model in differences alone (8.6) drops the term $\alpha u_{t-1}$ and lets the two series drift apart in its forecasts.

## The picture

The gap of today against the change of $y$ tomorrow.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] x = Column<double>("pair.csv", 1), y = Column<double>("pair.csv", 2);
var pair = Cointegration.EngleGranger<double>(y, x);
double[] gap = pair.Residuals[..^1];
double[] change = SeriesStatistics.Difference<double>(y);
NewFigure(6, 5); Plot(gap, change, Blue, 1, "o", null, 3); XLabel("gap yesterday"); YLabel("change of y today"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
static void Correct<T>() where T : IFloatingPointIeee754<T>
{
    var m = Cointegration.ErrorCorrection<T>(Column<T>("pair.csv", 2), Column<T>("pair.csv", 1));
    double alpha = double.CreateChecked(m.Adjustment);
    Console.WriteLine($"{typeof(T).Name,-9} adjustment {alpha:0.000}, short run {double.CreateChecked(m.ShortRun):0.000}, half life {Math.Log(0.5) / Math.Log(1 + alpha):0.0} steps");
}
Correct<double>(); Correct<Decimal64>();
```

```text
Double    adjustment -0.199, short run 0.813, half life 3.1 steps
Decimal64 adjustment -0.199, short run 0.813, half life 3.1 steps
```

## Check

The value of the tie: forecast $y$ 20 steps ahead, knowing the future of $x$, from every origin after 300. Estimates from the first 300 values only.

```ndsharp
var model = Cointegration.ErrorCorrection<double>(y.AsSpan(0, 300), x.AsSpan(0, 300));
// The same regression without the gap.
double[] dx = SeriesStatistics.Difference<double>(x), dy = SeriesStatistics.Difference<double>(y);
var plain = RegressionArima.Fit<double>(dy.AsSpan(0, 299), [Enumerable.Repeat(1.0, 299).ToArray(), dx[..299]], 0, 0);
double with = 0, without = 0; int origins = 0;
for (int s = 300; s + 20 <= y.Length; s++, origins++)
{
    double a = y[s - 1], b = y[s - 1];
    for (int t = s; t < s + 20; t++)
    {
        double u = a - model.LongRun.Intercept - model.LongRun.Slope * x[t - 1];
        a += model.Constant + model.Adjustment * u + model.ShortRun * dx[t - 1];
        b += plain.Coefficients[0] + plain.Coefficients[1] * dx[t - 1];
    }
    with += Math.Pow(y[s + 19] - a, 2); without += Math.Pow(y[s + 19] - b, 2);
}
Console.WriteLine($"20 steps ahead, RMSE: with the gap {Math.Sqrt(with / origins):0.00}, differences only {Math.Sqrt(without / origins):0.00}");
Check(with < without, "the tie helps");
```

```text
20 steps ahead, RMSE: with the gap 1.86, differences only 2.22
```

### Answer

Through the gap. Each step closes 20 % of yesterday's distance from the line ($\alpha = -0.199$), so half of a gap is gone in about 3 steps. Twenty steps ahead the model with the gap errs by 1.86, the model of the differences alone by 2.22: the second forgets where the line is.

## Limits

Here the future of $x$ was given. In real use it must be forecast too, with a second equation (a vector error correction model). A tie that held in the past can break: watch the gap (9).

## Exercises

1. What does $\alpha = 0$ mean?
2. And $\alpha = -1$?

### Solutions

1. Gaps are never closed: the series are not cointegrated.
2. The whole gap is closed in one step.

## Summary

- Model the changes, plus a pull towards the long-run line.
- The speed of adjustment has a half life.
