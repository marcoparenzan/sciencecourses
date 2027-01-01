# 7.2 ARMA models

**Question.** Neither the ACF nor the PACF cuts off. What then?

**You need:** 7.1, 3.5. **You get:** both kinds of memory in few parameters.

## The idea

Put autoregression and moving average together, **ARMA(p,q)**:

$$y_t = c + \sum_{i=1}^p \phi_i y_{t-i} + e_t + \sum_{j=1}^q \theta_j e_{t-j} \tag{1}$$

The point is **parsimony**: a pattern that would need a long AR or a long MA is often described by one coefficient of each. For ARMA(1,1) the ACF jumps to $\rho_1$ and then decays as $\rho_k = \phi\,\rho_{k-1}$; both ACF and PACF **tail off**.

| Model | ACF | PACF |
|---|---|---|
| AR(p) | tails off | cuts off at p |
| MA(q) | cuts off at q | tails off |
| ARMA(p,q) | tails off | tails off |

## The picture

**Simulated** data: $c=3$, $\phi=0.7$, $\theta=0.5$.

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
NewFigure(9, 8);
Subplot(3, 1, 1); Plot(Arange(200), y[..200], Blue, 1); Title("an ARMA(1,1)");
Correlogram(3, 1, 2, SeriesStatistics.Acf<double>(y, 12), y.Length, "ACF");
Correlogram(3, 1, 3, [1.0, .. SeriesStatistics.Pacf<double>(y, 12)], y.Length, "PACF");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

After lag 1 the ratio $r_k/r_{k-1}$ estimates $\phi$, and the mean is $c/(1-\phi)$.

```ndsharp
double[] r = SeriesStatistics.Acf<double>(y, 5);
for (int k = 1; k <= 5; k++) Console.WriteLine($"r{k} = {r[k]:0.000}" + (k > 1 ? $"   ratio {r[k] / r[k - 1]:0.00}" : ""));
Console.WriteLine($"mean {y.Average():0.00}, theory {3 / (1 - 0.7):0.00}");
```

```text
r1 = 0.826
r2 = 0.567   ratio 0.69
r3 = 0.388   ratio 0.68
r4 = 0.266   ratio 0.68
r5 = 0.196   ratio 0.74
mean 10.14, theory 10.00
```

## Check

The theoretical value $\rho_1 = \dfrac{(1+\phi\theta)(\phi+\theta)}{1+2\phi\theta+\theta^2}$.

```ndsharp
double rho1 = (1 + 0.35) * (0.7 + 0.5) / (1 + 0.7 + 0.25);
Console.WriteLine($"theory {rho1:0.000}, data {r[1]:0.000}");
Check(Abs(rho1 - r[1]) < 0.07, "matches the recipe");
```

```text
theory 0.831, data 0.826
```

### Answer

Combine both. The correlations decay with an almost constant ratio, 0.69, 0.68, 0.68, which estimates $\phi=0.7$; the first one, 0.826, is higher than $\phi$ because of $\theta$, as theory says (0.831). The mean is 10.14 against $c/(1-\phi)=10$.

## Limits

The table helps to guess the type, not the exact orders: sample correlations are noisy, and two different ARMA models can look alike. A common factor on both sides cancels and makes the parameters undetermined.

## Exercises

1. What is ARMA(1,1) with $\theta=-\phi$?
2. Which model is $y_t = 0.5y_{t-1}+e_t-0.5e_{t-1}$?

### Solutions

1. White noise around the mean: the factors cancel.
2. White noise again.

## Summary

- AR and MA together.
- Few parameters, both correlograms tail off.
