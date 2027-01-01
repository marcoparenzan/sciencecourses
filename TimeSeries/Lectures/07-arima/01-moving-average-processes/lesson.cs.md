# 7.1 Moving average processes

**Question.** A shock is felt today and tomorrow, and then never again. What does such a series look like?

**You need:** 3.2, 3.5. **You get:** memory that lasts exactly q steps.

## The idea

A **moving average process** of order $q$ is a finite mixture of the last shocks:

$$y_t = \mu + e_t + \theta_1 e_{t-1} + \dots + \theta_q e_{t-q} \tag{1}$$

Despite the name it is not the moving average of 2.2: the weights are on the **unseen shocks**, not on past values.

Two values more than $q$ steps apart share no shock, so their correlation is **exactly zero**: the ACF cuts off after lag $q$. For $q=1$

$$\rho_1 = \frac{\theta}{1+\theta^2}, \qquad \rho_k = 0 \;\; (k>1) \tag{2}$$

and $|\rho_1|$ can never exceed 0.5. The PACF, on the contrary, decays slowly. This is the mirror image of autoregression (3.6).

## The picture

**Simulated** data with $\mu=10$ and $\theta=0.8$.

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

double[] y = Column<double>("ma1.csv", 1);
NewFigure(9, 8);
Subplot(3, 1, 1); Plot(Arange(150), y[..150], Blue, 1); Title("an MA(1)");
Correlogram(3, 1, 2, SeriesStatistics.Acf<double>(y, 12), y.Length, "ACF");
Correlogram(3, 1, 3, [1.0, .. SeriesStatistics.Pacf<double>(y, 12)], y.Length, "PACF");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
static void First<T>() where T : IFloatingPointIeee754<T>
{
    var r = SeriesStatistics.Acf<T>(Column<T>("ma1.csv", 1), 4);
    Console.WriteLine($"{typeof(T).Name,-9} r1..r4 = " + string.Join("  ", D<T>(r).Skip(1).Select(v => $"{v:0.000}")));
}
First<double>(); First<Decimal64>();
Console.WriteLine($"theory: r1 = {0.8 / (1 + 0.64):0.000}, then 0");
```

```text
Double    r1..r4 = 0.492  0.006  -0.002  0.019
Decimal64 r1..r4 = 0.492  0.006  -0.002  0.019
theory: r1 = 0.488, then 0
```

## Check

Solve (2) backwards: which $\theta$ gives the observed $r_1$? There are two, $\theta$ and $1/\theta$.

```ndsharp
double r1 = SeriesStatistics.Acf<double>(y, 1)[1];
double r = Math.Min(r1, 0.4999);
double small = (1 - Math.Sqrt(1 - 4 * r * r)) / (2 * r), large = 1 / small;
Console.WriteLine($"theta = {small:0.00} or {large:0.00}");
Check(Abs(small / (1 + small * small) - large / (1 + large * large)) < 1e-9, "same correlation");
```

```text
theta = 0.83 or 1.20
```

### Answer

The memory is visible only at lag 1: $r_1=0.492$ against a theoretical 0.488, then 0.006, −0.002, 0.019. The same in `double` and `Decimal64`. From $r_1$ alone, $\theta$ could be 0.83 or 1.20: lesson 7.3 says which to keep.

## Limits

Solving (2) is a poor estimator, above all when $r_1$ is near 0.5, where a tiny change of $r_1$ moves $\theta$ a lot. Estimation comes in 7.5 and 7.6.

## Exercises

1. What is the forecast of an MA(1) two steps ahead?
2. Why can $|\rho_1|$ not exceed 0.5?

### Solutions

1. The mean $\mu$: both shocks of the future are unknown.
2. $\theta/(1+\theta^2)$ is largest at $\theta=\pm1$, where it is 0.5.

## Summary

- MA(q): the last q shocks.
- ACF cuts off at q.
