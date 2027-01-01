# 3.9 Partial autocorrelation and the order

**Question.** How many past values does the model really need?

**You need:** 3.8. **You get:** how to choose p.

## The idea

The autocorrelation at lag 2 of an AR(1) is not zero: $y_t$ is linked to $y_{t-2}$ **through** $y_{t-1}$. The **partial** autocorrelation at lag $k$ removes the effect of the values in between. It is exactly the last coefficient of an AR($k$):

$$\mathrm{pacf}(k) = \kappa_k = \varphi_{kk} \tag{1}$$

So for an AR($p$) the PACF **cuts off** after lag $p$. Estimated values are noisy: compare with $\pm1.96/\sqrt n$.

A moving average process (7.1) does the opposite: its ACF cuts off and its PACF decays.

Another way to choose the order: try each and keep the one that **forecasts** best on unseen data.

## The picture

ACF and PACF of two **simulated** series: an AR(2) and a moving average MA(1).

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] ar = Column<double>("ar2.csv", 1), ma = Column<double>("ma1.csv", 1);
double[] lags = Arange(12).Map(i => i + 1);
double limit = 1.96 / Math.Sqrt(600);
NewFigure(10, 6);
int panel = 1;
foreach (var (name, v) in new[] { ("AR(2)", ar), ("MA(1)", ma) })
{
    Subplot(2, 2, panel++); Bar(lags, SeriesStatistics.Acf<double>(v, 12)[1..], 0.4, Gray); Plot(lags, lags.Map(_ => limit), Orange, 1, "--"); YLim(-0.6, 1); Title(name + " ACF");
    Subplot(2, 2, panel++); Bar(lags, SeriesStatistics.Pacf<double>(v, 12)[..12], 0.4, Blue); Plot(lags, lags.Map(_ => limit), Orange, 1, "--"); YLim(-0.6, 1); Title(name + " PACF");
}
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

The first partial autocorrelations, and the one-step error of each order on the last 100 values.

```ndsharp
static void Orders<T>() where T : IFloatingPointIeee754<T>
{
    T[] v = Column<T>("ar2.csv", 1);
    Console.WriteLine($"{typeof(T).Name} PACF 1..4: " + string.Join("  ", SeriesStatistics.Pacf<T>(v, 4).Take(4).Select(k => double.CreateChecked(k).ToString("0.000"))));
    foreach (int p in new[] { 1, 2, 3, 6 })
    {
        var folds = RollingOrigin.Evaluate<T>(v, 500, 1, (past, h) => ArModel.FitYuleWalker<T>(past, p).Forecast(past, h));
        Console.WriteLine($"AR({p}): one-step MAE {folds.Average(f => double.CreateChecked(f.Mae)):0.000}");
    }
}
Orders<double>();
```

```text
Double PACF 1..4: 0.787  -0.440  0.015  -0.028
AR(1): one-step MAE 1.004
AR(2): one-step MAE 0.911
AR(3): one-step MAE 0.910
AR(6): one-step MAE 0.913
```

## Check

The last coefficient of an AR(3) fit is the PACF at lag 3.

```ndsharp
double last = ArModel.FitYuleWalker<double>(ar, 3).Phi[2], partial = SeriesStatistics.Pacf<double>(ar, 3)[2];
Console.WriteLine($"{last:0.0000} and {partial:0.0000}");
Check(Abs(last - partial) < 1e-12, "equation (1)");
```

```text
0.0149 and 0.0149
```

### Answer

As many as the PACF shows, checked by forecasting. It is 0.787, $-0.440$ and then near zero, and the one-step error drops from 1.004 (AR 1) to 0.911 (AR 2), with no gain after that.

## Limits

Real series rarely cut off cleanly. The plots suggest candidates; a backtest or an information criterion (7.8) chooses.

## Exercises

1. What PACF do you expect from white noise?
2. Why is AR(6) not much worse than AR(2) here?

### Solutions

1. All values inside the band.
2. The extra coefficients are estimated near zero: they add little noise with 500 points.

## Summary

- PACF at lag $k$ is the last coefficient of AR($k$).
- It cuts off at the order of an autoregression.
