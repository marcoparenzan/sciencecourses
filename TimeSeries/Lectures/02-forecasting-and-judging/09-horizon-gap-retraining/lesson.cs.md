# 2.9 Horizon, gap and retraining

**Question.** How far ahead, with what delay, and how often refitted: does the test match the real job?

**You need:** 2.7. **You get:** the three choices that make a backtest match its use.

## The idea

A backtest must imitate the work the forecast will do.

- **Horizon** $h$: how far ahead the decision looks. Errors grow with it. On a random walk the error variance is $h\sigma^2$. On a stationary series it grows and then **stops**, at the variance of the series: far enough ahead, the past says nothing more than the average.
- **Gap**: if data arrive late, at time $T$ the newest value is $y_{T-g}$, and the forecast really spans $g+h$ steps.
- **Retraining**: refit at every origin, or keep the parameters for months. Refitting adapts; keeping is cheaper and shows how quickly a model ages.

For an AR(1), $y_t = c+\varphi y_{t-1}+e_t$:

$$\mathrm{Var}(e_{T+h|T}) = \sigma^2\,\frac{1-\varphi^{2h}}{1-\varphi^2} \tag{1}$$

## The picture

The error of one-to-forty steps ahead: a **simulated** walk and a **simulated** AR(1) with $\varphi=0.85$, $\sigma=1$.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] walk = Column<double>("walk.csv", 1), ar = Column<double>("ar1.csv", 1), h = Arange(40).Map(i => i + 1);
static double[] Rmse(double[] y, Func<double[], int, double[]> method)
{
    var folds = RollingOrigin.Evaluate<double>(y, 200, 40, method, step: 1);
    return Enumerable.Range(0, 40).Select(k => Math.Sqrt(folds.Average(f => Math.Pow(f.Actual[k] - f.Forecast[k], 2)))).ToArray();
}
Func<double[], int, double[]> naive = (p, n) => ReferenceForecasts.Naive<double>(p, n);
Func<double[], int, double[]> fitted = (p, n) => ArModel.FitYuleWalker<double>(p, 1).Forecast(p, n);
double[] onWalk = Rmse(walk, naive), onAr = Rmse(ar, fitted);
NewFigure(9, 4.5);
Plot(h, onWalk, Orange, 2, "o", "walk, naive", 4); Plot(h, h.Map(Math.Sqrt), Orange, 1, "--", "sqrt(h)");
Plot(h, onAr, Blue, 2, "o", "AR(1), fitted", 4); Plot(h, h.Map(k => Math.Sqrt((1 - Math.Pow(0.85, 2 * k)) / (1 - 0.85 * 0.85))), Blue, 1, "--", "equation (1)");
XLabel("steps ahead h"); YLabel("RMSE"); Legend("upper left"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

A delay of 5 steps, and parameters frozen at the first 200 values against parameters refitted at every origin. One step of horizon.

```ndsharp
var frozen = ArModel.FitYuleWalker<double>(ar[..200], 1);
Func<double[], int, double[]> keep = (p, n) => frozen.Forecast(p, n);
foreach (int gap in new[] { 0, 5 })
{
    double refit = RollingOrigin.Evaluate<double>(ar, 200, 1, fitted, 1, gap).Average(f => f.Mae);
    double kept = RollingOrigin.Evaluate<double>(ar, 200, 1, keep, 1, gap).Average(f => f.Mae);
    Console.WriteLine($"gap {gap}: refitted MAE {refit:0.000}   frozen MAE {kept:0.000}");
}
```

```text
gap 0: refitted MAE 0.872   frozen MAE 0.877
gap 5: refitted MAE 1.576   frozen MAE 1.589
```

## Check

Far ahead, the error of the stationary series must approach its own standard deviation.

```ndsharp
double deviation = Math.Sqrt(SeriesStatistics.Autocovariance<double>(ar, 0)[0]);
Console.WriteLine($"RMSE at h = 40: {onAr[39]:0.000}; standard deviation of the series: {deviation:0.000}");
Check(Abs(onAr[39] / deviation - 1) < 0.15, "the forecast has become the average");
```

```text
RMSE at h = 40: 2.055; standard deviation of the series: 1.982
```

### Answer

Only if the three choices copy the real job. Here a delay of 5 steps raises the MAE from 0.87 to 1.58, while freezing the parameters costs almost nothing, because this simulated series does not change. The error of the walk keeps growing; that of the AR series levels off at 2.06, close to its standard deviation of 1.98.

## Limits

The AR series here was built with constant parameters, so freezing costs almost nothing. Real series change, and then the difference between the two columns is the thing to watch.

## Exercises

1. A forecast is used to order stock that takes two weeks to arrive. What are $g$ and $h$?
2. Why must errors at large $h$ from overlapping origins not be treated as independent?

### Solutions

1. $g$ is the delay with which data arrive, $h$ the two weeks until the goods are there.
2. Origins one step apart share almost all their future values: 500 of them are far fewer independent experiments.

## Summary

- Match horizon, delay and refitting to the real use.
- Walk errors grow as $\sqrt h$; stationary errors level off.
