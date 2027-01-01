# 6.7 Likelihood and the choice of the variances

**Question.** $Q$ and $R$ are not given. Can the data choose them?

**You need:** 6.3. **You get:** estimating Q and R from the data.

## The idea

Before seeing $y_t$ the filter announces its distribution: normal with mean $Hx_{t|t-1}$ and variance $S_t$. The probability density of what actually came, multiplied over time, is the **likelihood** of the parameters. Its logarithm is

$$\ln L = -\frac12\sum_t\left(\ln 2\pi S_t + \frac{v_t^2}{S_t}\right), \qquad v_t = y_t - Hx_{t|t-1} \tag{1}$$

This is the **prediction error decomposition**. Maximise it over $Q$ and $R$. It rewards small errors and honest variances at once: announcing a huge $S_t$ avoids surprises but pays in the first term.

Search the variances on a logarithmic scale: they are positive, and their magnitude matters.

## The picture

The log-likelihood along $Q$, with $R$ at its true value 9.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] y = Column<double>("level.csv", 1);
static double LogL(double[] y, double q, double r) => KalmanFilter.LocalLevel<double>(q, r, y[0], 10000).Filter(y).LogLikelihood;
double[] qs = Arange(41).Map(i => Math.Pow(10, -2 + i / 15.0));
NewFigure(9, 4.2); Semilogx(qs, qs.Map(q => LogL(y, q, 9)), Blue, 2); XLabel("Q"); YLabel("log-likelihood"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

Both variances, searched with the simplex over their logarithms.

```ndsharp
double[] best = Optimizer.NelderMead<double>(p => -LogL(y, Math.Exp(p[0]), Math.Exp(p[1])), [0, 0], 1.0);
double q = Math.Exp(best[0]), r = Math.Exp(best[1]);
Console.WriteLine($"Q = {q:0.00}, R = {r:0.00}, log-likelihood {LogL(y, q, r):0.00} (at the true 1 and 9: {LogL(y, 1, 9):0.00})");
Console.WriteLine($"implied alpha {KalmanFilter.LocalLevelSteadyStateGain<double>(q, r):0.000}");
```

```text
Q = 1.09, R = 9.21, log-likelihood -813.28 (at the true 1 and 9: -813.38)
implied alpha 0.290
```

## Check

The maximum must be at least as high as the true values.

```ndsharp
Check(LogL(y, q, r) >= LogL(y, 1, 9) - 1e-9, "a maximum");
Check(Abs(r - 9) < 2.5 && q > 0.3 && q < 3, "near the recipe");
Console.WriteLine("checked");
```

```text
checked
```

### Answer

Yes. Maximum likelihood gives $Q=1.09$ and $R=9.21$, close to the recipe and far better than the moments of 6.1, with an implied $\alpha$ of 0.290. Its log-likelihood, −813.28, is slightly above the one of the true values, −813.38: the data cannot tell the two apart.

## Limits

With short series the surface is flat and the estimates are very uncertain; one of the variances may go to zero. The start has little weight here because the initial variance is large, but it does enter (1).

## Exercises

1. Why search logarithms?
2. Can log-likelihoods of two different series be compared?

### Solutions

1. They are positive by construction and can differ by orders of magnitude.
2. No: it depends on the length and the units of the data.

## Summary

- The filter gives the likelihood for free.
- Maximise it to estimate the variances.
