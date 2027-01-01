# 7.7 Looking at the residuals

**Question.** The model is fitted. Has it taken everything predictable out of the series?

**You need:** 7.6, 3.7. **You get:** the test a model must pass.

## The idea

If the model is right, its one-step errors are **white noise**. Look at

1. the residuals in time: no drift, no change of spread, no isolated giants;
2. their ACF: no bar far outside $\pm1.96/\sqrt n$;
3. the **Ljung-Box** statistic on the first $h$ lags,

$$Q = n(n+2)\sum_{k=1}^{h}\frac{r_k^2}{n-k} \tag{1}$$

which for white noise follows a $\chi^2$ with $h-m$ degrees of freedom, $m$ being the number of fitted coefficients;
4. their histogram, if intervals will assume normality (10.2).

Passing does not prove the model right. Failing proves something is missing.

## The picture

Fit an AR(1), which is too simple, and an ARMA(1,1).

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
var simple = ArimaEstimation.Fit<double>(y, 1, 0, 0).Model;
var full = ArimaEstimation.Fit<double>(y, 1, 0, 1).Model;
double[] a = simple.Residuals(y)[1..], b = full.Residuals(y)[1..];
NewFigure(9, 4.2);
Correlogram(1, 2, 1, SeriesStatistics.Acf<double>(a, 12), a.Length, "residuals of AR(1)");
Correlogram(1, 2, 2, SeriesStatistics.Acf<double>(b, 12), b.Length, "residuals of ARMA(1,1)");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
foreach (var (name, e, m) in new[] { ("AR(1)", a, 1), ("ARMA(1,1)", b, 2) })
{
    var test = SeriesStatistics.LjungBox<double>(e, 12, m);
    Console.WriteLine($"{name,-9} r1 = {SeriesStatistics.Acf<double>(e, 1)[1]:0.000}, Ljung-Box p = {test.PValue:0.0000}");
}
```

```text
AR(1)     r1 = 0.302, Ljung-Box p = 0.0000
ARMA(1,1) r1 = -0.003, Ljung-Box p = 0.3721
```

## Check

And the shape: for normal errors about 95 % lie within 1.96 standard deviations.

```ndsharp
double sd = Math.Sqrt(full.InnovationVariance);
double share = b.Count(v => Math.Abs(v) <= 1.96 * sd) / (double)b.Length;
Console.WriteLine($"{share:P1} of the residuals inside 1.96 sd");
Check(Abs(share - 0.95) < 0.03, "about 95 %");
```

```text
94.7 % of the residuals inside 1.96 sd
```

### Answer

AR(1) leaves a correlation of 0.30 at lag 1 and fails Ljung-Box badly. ARMA(1,1) leaves nothing ($r_1=-0.003$, $p=0.37$), with about 95 % of its residuals within 1.96 standard deviations.

## Limits

Residuals look better than future errors, because the coefficients were chosen on them. A backtest (2.7) is still needed. With very long series the test rejects for tiny, useless correlations.

## Exercises

1. Why subtract the number of fitted coefficients from the degrees of freedom?
2. The residual ACF has one bar at lag 7: what would you try?

### Solutions

1. Fitting removes some correlation by construction.
2. A term at lag 7: perhaps a weekly season.

## Summary

- Good residuals are white.
- ACF and Ljung-Box, then the backtest.
