# 7.8 Choosing the order

**Question.** Which $p$ and $q$?

**You need:** 7.7, 3.9. **You get:** AICc to choose p and q.

## The idea

More coefficients always raise the likelihood of the data used to fit. The price is set by an **information criterion** (3.9):

$$\mathrm{AIC} = 2k - 2\ln L, \qquad \mathrm{AICc} = \mathrm{AIC} + \frac{2k(k+1)}{n-k-1} \tag{1}$$

The smallest wins. Fit all pairs up to a modest limit, take the best, and check its residuals (7.7).

Two warnings. Compare only models with the **same $d$** and the same data: differencing changes what is being explained. And values within about 2 of the best are equally supported: prefer the simpler one.

## The picture

AICc for all $p,q\le3$, relative to the best.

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

double[] y = Column<double>("arma11.csv", 1);
var table = new Dictionary<(int, int), double>();
for (int p = 0; p <= 3; p++) for (int q = 0; q <= 3; q++) table[(p, q)] = ArimaEstimation.Fit<double>(y, p, 0, q).Aicc;
double best = table.Values.Min();
Console.WriteLine("       q=0     q=1     q=2     q=3");
for (int p = 0; p <= 3; p++) Console.WriteLine($"p={p} " + string.Join(" ", Enumerable.Range(0, 4).Select(q => $"{table[(p, q)] - best,7:0.0}")));
```

```text
       q=0     q=1     q=2     q=3
p=0   800.8   255.8    89.5    38.3
p=1   114.8     0.0     1.9     3.8
p=2    31.2     1.9     3.1     5.9
p=3    12.9     3.9     5.9     7.2
```

## Compute

```ndsharp
var chosen = ArimaEstimation.Select<double>(y, 3, 0, 3);
Console.WriteLine($"chosen: p = {chosen.Model.P}, q = {chosen.Model.Q}, AICc {chosen.Aicc:0.0}");
Console.WriteLine($"Ljung-Box p of its residuals: {SeriesStatistics.LjungBox<double>(chosen.Model.Residuals(y)[chosen.Model.P..], 12, chosen.Model.P + chosen.Model.Q).PValue:0.000}");
```

```text
chosen: p = 1, q = 1, AICc 1739.3
Ljung-Box p of its residuals: 0.372
```

## Check

The chosen model against the next ones on the last 100 values, one step ahead.

```ndsharp
foreach (var (p, q) in new[] { (1, 0), (1, 1), (3, 3) })
{
    var m = ArimaEstimation.Fit<double>(y[..500], p, 0, q).Model;
    double[] e = m.Residuals(y)[500..];
    Console.WriteLine($"ARMA({p},{q}): RMSE of the last 100 one-step forecasts {Math.Sqrt(e.Average(v => v * v)):0.000}");
}
```

```text
ARMA(1,0): RMSE of the last 100 one-step forecasts 1.308
ARMA(1,1): RMSE of the last 100 one-step forecasts 1.131
ARMA(3,3): RMSE of the last 100 one-step forecasts 1.165
```

### Answer

AICc picks $p=1$, $q=1$, the orders of the recipe (1739.3); ARMA(1,2) and ARMA(2,1) are only 1.9 behind, and the simpler one wins. On the last 100 values it also forecasts best: 1.131 against 1.308 for AR(1) and 1.165 for ARMA(3,3). The Python twin shows the parsimony argument from the other side: pure autoregressions need five lags to compete.

## Limits

A criterion ranks the candidates offered to it; it says nothing about those left out. Large automatic searches find lucky combinations.

## Exercises

1. Why can AIC of $d=0$ and $d=1$ models not be compared?
2. Which penalises more heavily on long series, AIC or BIC ($k\ln n$)?

### Solutions

1. They model different data ($y$ and $\nabla y$).
2. BIC, as soon as $\ln n>2$.

## Summary

- Likelihood minus a price per parameter.
- Same data, same $d$, then check residuals.
