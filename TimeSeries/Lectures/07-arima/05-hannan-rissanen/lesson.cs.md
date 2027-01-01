# 7.5 Estimating without optimising: Hannan and Rissanen

**Question.** The regression has past shocks as inputs, and shocks are never observed. How?

**You need:** 7.2, 3.8. **You get:** ARMA coefficients by two least squares.

## The idea

Hannan and Rissanen (1982): estimate the shocks first.

1. Fit a **long autoregression** by least squares. Its residuals $\hat e_t$ are good estimates of the shocks, since an invertible ARMA is an AR of infinite order (7.3).
2. Regress $y_t$ on $y_{t-1..t-p}$ and on $\hat e_{t-1..t-q}$.

$$y_t = c + \sum_i \phi_i y_{t-i} + \sum_j \theta_j \hat e_{t-j} + \varepsilon_t \tag{1}$$

Two linear problems: no starting values, no iterations, no local minima. In large samples it is less efficient than maximum likelihood, and it is a very good place to start.

## The picture

The shocks estimated by a long AR against the ones we would get from the true model.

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
var longAr = ArModel.FitYuleWalker<double>(y, 20);
var truth = new ArimaModel<double>(1, 0, 1, 3, [0.7], [0.5], 1);
double[] known = truth.Residuals(y), estimated = new double[y.Length];
for (int t = 20; t < y.Length; t++) estimated[t] = y[t] - longAr.Mean - Enumerable.Range(1, 20).Sum(i => longAr.Phi[i - 1] * (y[t - i] - longAr.Mean));
NewFigure(5.5, 5); Plot(known[20..], estimated[20..], Blue, 1, "o", markerSize: 3); XLabel("shock from the true model"); YLabel("shock from the long AR"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
static void Hr<T>() where T : IFloatingPointIeee754<T>
{
    var m = ArimaModel.FitHannanRissanen<T>(Column<T>("arma11.csv", 1), 1, 0, 1);
    Console.WriteLine($"{typeof(T).Name,-9} c = {double.CreateChecked(m.Constant):0.000}, phi = {double.CreateChecked(m.Phi[0]):0.000}, theta = {double.CreateChecked(m.Theta[0]):0.000}, variance {double.CreateChecked(m.InnovationVariance):0.00}");
}
Hr<double>(); Hr<float>(); Hr<Decimal64>();
Console.WriteLine("recipe    c = 3.000, phi = 0.700, theta = 0.500, variance 1.00");
```

```text
Double    c = 2.989, phi = 0.707, theta = 0.510, variance 1.05
Single    c = 2.989, phi = 0.707, theta = 0.510, variance 1.05
Decimal64 c = 2.989, phi = 0.707, theta = 0.510, variance 1.05
recipe    c = 3.000, phi = 0.700, theta = 0.500, variance 1.00
```

## Check

```ndsharp
var fit = ArimaModel.FitHannanRissanen<double>(y, 1, 0, 1);
Check(Abs(fit.Phi[0] - 0.7) < 0.1 && Abs(fit.Theta[0] - 0.5) < 0.12, "near the recipe");
var corr = Correlation.Pearson<double>(known[20..], estimated[20..]);
Console.WriteLine($"correlation of the two shocks {corr:0.000}");
```

```text
correlation of the two shocks 0.987
```

### Answer

Estimate the shocks first. Those of a long AR correlate 0.987 with the ones of the true model, and the second regression gives $c=2.99$, $\phi=0.707$, $\theta=0.510$, close to 3, 0.7 and 0.5, in `double`, `float` and `Decimal64` alike.

## Limits

The length of the first autoregression is a choice. Nothing forces the result to be stationary or invertible: test it (7.3).

## Exercises

1. What does step 2 become for a pure AR?
2. Why is a long AR able to imitate an MA?

### Solutions

1. The same AR regression: there are no past shocks in it.
2. An invertible MA is an AR($\infty$) with weights that fade.

## Summary

- Shocks first, by a long AR.
- Then one ordinary regression.
