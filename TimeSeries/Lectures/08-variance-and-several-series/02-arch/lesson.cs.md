# 8.2 ARCH: variance that reacts

**Question.** How can a model say that a large shock today makes tomorrow more uncertain?

**You need:** 8.1. **You get:** the first model of a changing variance.

## The idea

Engle (1982). Let the variance be a function of the last shock:

$$e_t = \sigma_t z_t, \qquad \sigma_t^2 = \omega + \alpha\, e_{t-1}^2, \qquad z_t\sim N(0,1) \tag{1}$$

This is **ARCH(1)**. The shocks stay uncorrelated, but their squares follow an autoregression. The long run variance is $\omega/(1-\alpha)$.

A side effect matters: mixing normal variables with different variances gives **fat tails**. The kurtosis is $3(1-\alpha^2)/(1-3\alpha^2)$, above the normal value 3: extreme days are more frequent than a normal distribution would predict.

## The picture

**Simulated** ARCH(1) with $\omega=0.5$, $\alpha=0.5$: today's square against yesterday's shock.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

static void Correlogram(int rows, int cols, int index, double[] values, int n, string title)
{
    var k = Arange(values.Length - 1).Map(i => i + 1);
    var band = 1.96 / Math.Sqrt(n);
    Subplot(rows, cols, index); Bar(k, values[1..], color: Blue, width: 0.5); Plot(k, k.Map(_ => band), Gray, 1, "--"); Plot(k, k.Map(_ => -band), Gray, 1, "--"); Title(title);
}

double[] e = Column<double>("arch.csv", 1);
NewFigure(7, 4.8); Plot(e[..^1], e[1..].Map(v => v * v), Blue, 1, "o", markerSize: 3);
double[] grid = Arange(81).Map(i => -4 + i * 0.1);
Plot(grid, grid.Map(v => 0.5 + 0.5 * v * v), Orange, 2, label: "sigma squared"); YLim(0, 16); Legend("upper center"); XLabel("shock yesterday"); YLabel("square today"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

ARCH(1) is GARCH(1,1) with $\beta=0$. Estimate $\alpha$ by likelihood, with $\omega$ tied to the sample variance.

```ndsharp
static void Fit<T>() where T : IFloatingPointIeee754<T>
{
    T[] e = Column<T>("arch.csv", 1);
    T s2 = T.Zero;
    foreach (var v in e) s2 += v * v;
    s2 /= T.CreateChecked(e.Length);
    T best = T.NegativeInfinity, alpha = T.Zero;
    for (int i = 1; i < 100; i++)
    {
        T a = T.CreateChecked(i) / T.CreateChecked(100);
        T ll = new Garch11<T>(s2 * (T.One - a), a, T.Zero).LogLikelihood(e);
        if (ll > best) (best, alpha) = (ll, a);
    }
    Console.WriteLine($"{typeof(T).Name,-9} alpha = {double.CreateChecked(alpha):0.00}, omega = {double.CreateChecked(s2 * (T.One - alpha)):0.000}");
}
Fit<double>(); Fit<float>(); Fit<Decimal64>();
```

```text
Double    alpha = 0.55, omega = 0.542
Single    alpha = 0.55, omega = 0.542
Decimal64 alpha = 0.55, omega = 0.542
```

## Check

Fat tails: count the days beyond three standard deviations. A normal variable does it 0.27 % of the time.

```ndsharp
double variance = e.Average(v => v * v);
double kurtosis = e.Average(v => v * v * v * v) / (variance * variance);
double beyond = e.Count(v => Math.Abs(v) > 3 * Math.Sqrt(variance)) / (double)e.Length;
Console.WriteLine($"kurtosis {kurtosis:0.0} (normal 3), beyond 3 sd {beyond:P2}");
Check(kurtosis > 3.5 && beyond > 0.0027, "fat tails");
```

```text
kurtosis 10.6 (normal 3), beyond 3 sd 1.27 %
```

### Answer

Make the variance a function of yesterday\'s squared shock. Likelihood gives $\alpha=0.55$ (recipe 0.5), the same in three numeric types. The data have a kurtosis of 10.6 and 1.27 % of days beyond three standard deviations, about five times what a normal variable would give.

## Limits

ARCH(1) forgets after one step; real clusters last longer and need many lags, or 8.3. The sample kurtosis of heavy tailed data is very unstable.

## Exercises

1. What does $\alpha=0$ give?
2. Why must $\omega$ be positive and $\alpha$ non negative?

### Solutions

1. Constant variance: ordinary white noise.
2. To keep the variance positive whatever the past.

## Summary

- Variance depends on the last shock.
- Uncorrelated shocks, fat tails.
