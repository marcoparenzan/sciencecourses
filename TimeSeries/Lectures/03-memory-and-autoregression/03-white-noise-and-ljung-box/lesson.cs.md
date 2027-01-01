# 3.3 White noise and the Ljung-Box test

**Question.** Is there anything left to model in what remains?

**You need:** 3.2. **You get:** one test for many lags at once.

## The idea

After a model, the **residuals** should be white noise: whatever structure they still have is information the model missed.

Looking at 20 separate bars invites mistakes: about one in twenty leaves the band by chance. The **Ljung-Box** statistic judges them together:

$$Q = n(n+2)\sum_{k=1}^{h}\frac{r_k^2}{n-k} \tag{1}$$

If the series is white noise, $Q$ follows approximately a $\chi^2$ distribution with $h$ degrees of freedom. When the $r_k$ come from the residuals of a model with $p$ fitted parameters, the degrees of freedom are $h-p$.

The **p-value** is the probability of a $Q$ at least this large if there were no memory. Small means: memory is there. Large does not prove there is none.

## The picture

Residuals of two models of a **simulated** AR(2): an AR(1), which is too small, and an AR(2).

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] y = Column<double>("ar2.csv", 1);
static double[] Residuals(double[] v, int p)
{
    var model = ArModel.FitYuleWalker<double>(v, p);
    return Enumerable.Range(p, v.Length - p).Select(t => v[t] - model.Forecast(v[(t - p)..t], 1)[0]).ToArray();
}
double[] lags = Arange(20).Map(i => i + 1);
NewFigure(9, 6);
Subplot(2, 1, 1); Bar(lags, SeriesStatistics.Acf<double>(Residuals(y, 1), 20)[1..], 0.4, Orange); Title("residuals of AR(1)"); YLim(-0.4, 0.4);
Subplot(2, 1, 2); Bar(lags, SeriesStatistics.Acf<double>(Residuals(y, 2), 20)[1..], 0.4, Blue); Title("residuals of AR(2)"); YLim(-0.4, 0.4); XLabel("lag");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
static void Test<T>(string name, T[] v, int fitted) where T : IFloatingPointIeee754<T>
{
    var (q, df, p) = SeriesStatistics.LjungBox<T>(v, 20, fitted);
    Console.WriteLine($"{name,-18} Q = {double.CreateChecked(q),7:0.0}  df = {df}  p = {double.CreateChecked(p):0.000}");
}
Test("noise", Column<double>("noise.csv", 1), 0);
Test("the series", y, 0);
Test("residuals AR(1)", Residuals(y, 1), 1);
Test("residuals AR(2)", Residuals(y, 2), 2);
```

```text
noise              Q =    10.8  df = 20  p = 0.952
the series         Q =   547.9  df = 20  p = 0.000
residuals AR(1)    Q =   152.0  df = 19  p = 0.000
residuals AR(2)    Q =     9.0  df = 18  p = 0.960
```

## Check

Equation (1) by hand.

```ndsharp
double[] r = SeriesStatistics.Acf<double>(y, 20);
double byHand = y.Length * (y.Length + 2.0) * Enumerable.Range(1, 20).Sum(k => r[k] * r[k] / (y.Length - k));
Check(Abs(byHand - SeriesStatistics.LjungBox<double>(y, 20).Statistic) < 1e-9, "same Q");
Console.WriteLine($"Q = {byHand:0.0}");
```

```text
Q = 547.9
```

### Answer

The test says. The series itself has $Q = 547.9$: plenty of memory. After an AR(1), $Q = 152.0$: still plenty. After an AR(2), $Q = 9.0$ with $p = 0.96$: nothing left that this test can see.

## Limits

The test looks at straight-line memory only. Residuals can pass it and still have changing variance (8.1).

## Exercises

1. With $n$ very large, what happens to the p-value for a tiny $r_1 = 0.02$?
2. Why subtract $p$ from the degrees of freedom?

### Solutions

1. It becomes small: with enough data even a useless correlation is "significant".
2. Fitting makes the residual correlations smaller than those of true noise would be.

## Summary

- Good residuals look like white noise.
- Ljung-Box judges many lags at once.
