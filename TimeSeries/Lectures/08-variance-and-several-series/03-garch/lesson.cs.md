# 8.3 GARCH

**Question.** Clusters last weeks. Must the model have weeks of lags?

**You need:** 8.2. **You get:** long memory of volatility with three numbers.

## The idea

Bollerslev (1986) adds the previous variance:

$$\sigma_t^2 = \omega + \alpha\, e_{t-1}^2 + \beta\, \sigma_{t-1}^2 \tag{1}$$

**GARCH(1,1)**. $\alpha$ is the reaction to news, $\beta$ the inertia. Unrolling (1) shows an ARCH with infinitely many lags and weights $\alpha\beta^k$: exponential smoothing of the squared shocks, with a floor.

The **persistence** $\alpha+\beta$ must be below 1 for a finite long run variance $\omega/(1-\alpha-\beta)$. Parameters come from maximum likelihood; **variance targeting** sets $\omega = s^2(1-\alpha-\beta)$ and leaves two numbers to search.

## The picture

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

double[] y = Column<double>("returns.csv", 1);
var model = Garch11.FitVarianceTargeting<double>(y);
double[] sigma = model.ConditionalVariances(y).Map(v => Math.Sqrt(v));
NewFigure(9, 4.5); Plot(Arange(1500), y.Map(v => Math.Abs(v)), Gray, 0.6, label: "|change|"); Plot(Arange(1500), sigma, Blue, 1.8, label: "sigma"); Legend("upper left"); XLabel("day"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
Console.WriteLine($"omega = {model.Omega:0.000}, alpha = {model.Alpha:0.000}, beta = {model.Beta:0.000}  (recipe 0.050, 0.100, 0.850)");
Console.WriteLine($"persistence {model.Persistence:0.000}, long run sd {Math.Sqrt(model.UnconditionalVariance):0.000}");
var dec = new Garch11<Decimal64>(Decimal64.CreateChecked(model.Omega), Decimal64.CreateChecked(model.Alpha), Decimal64.CreateChecked(model.Beta));
Console.WriteLine($"log-likelihood: double {model.LogLikelihood(y):0.00}, Decimal64 {double.CreateChecked(dec.LogLikelihood(Column<Decimal64>("returns.csv", 1))):0.00}");
```

```text
omega = 0.071, alpha = 0.083, beta = 0.837  (recipe 0.050, 0.100, 0.850)
persistence 0.921, long run sd 0.945
log-likelihood: double -2018.45, Decimal64 -2018.45
```

## Check

Divide each change by its $\sigma_t$: what is left should have no clustering.

```ndsharp
double[] z = y.Map(sigma, (v, s) => v / s);
var test = SeriesStatistics.LjungBox<double>(z.Map(v => v * v), 20, 2);
Console.WriteLine($"standardised: variance {z.Average(v => v * v):0.00}, Ljung-Box p of squares {test.PValue:0.000}");
Check(test.PValue > 0.01, "clustering explained");
```

```text
standardised: variance 1.00, Ljung-Box p of squares 0.154
```

### Answer

No: one lag of the variance is enough. The fit gives $\alpha=0.083$, $\beta=0.837$, persistence 0.92 (recipe 0.95), with 1500 points: the parameters are only roughly right. After dividing by $\sigma_t$ the squares show no significant memory.

## Limits

Good and bad surprises count the same, which for prices is often untrue (asymmetric versions exist). The parameters are estimated poorly on short series: a few hundred points are not enough.

## Exercises

1. What are the weights of past squared shocks?
2. What happens when $\alpha+\beta=1$?

### Solutions

1. $\alpha\beta^{k-1}$ for the shock $k$ days back.
2. No finite long run variance; shocks to the variance never fade (integrated GARCH).

## Summary

- Reaction $\alpha$, inertia $\beta$.
- Three numbers, long memory.
