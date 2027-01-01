# 4.1 Weights that fade

**Question.** Should a value from a year ago count as much as yesterday's?

**You need:** 2.2. **You get:** weighted averages of the past.

## The idea

The mean gives every past value the weight $1/n$; the naive forecast gives all of it to the last one. In between, weights that **fade** with age:

$$\hat y_{T+1} = \sum_{j=0}^{T-1} w_j\, y_{T-j}, \qquad w_j = \alpha(1-\alpha)^j \tag{1}$$

with $0<\alpha\le1$. Each step back multiplies the weight by $1-\alpha$. The sum of all weights is $1-(1-\alpha)^T$, close to 1 once the series is long.

The **half-life**, the age at which a weight has halved, is $\ln(1/2)/\ln(1-\alpha)$. A large $\alpha$ reacts fast and follows noise; a small one is calm and slow.

A moving average over the last $w$ values is the other common choice: equal weights, then a cliff. An old outlier leaves it all at once.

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

double[] age = Arange(40);
NewFigure(9, 4.2);
foreach (var (a, color) in new[] { (0.1, Blue), (0.3, Green), (0.7, Orange) })
    Plot(age, age.Map(j => a * Math.Pow(1 - a, j)), color, 2, "o-", $"alpha {a}", 3);
Plot(age, age.Map(j => j < 10 ? 0.1 : 0), Gray, 1.5, "--", "moving average of 10");
XLabel("age of the value, steps"); YLabel("weight"); Legend("upper right"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
static void Weights<T>(params string[] alphas) where T : IFloatingPointIeee754<T>
{
    foreach (var text in alphas)
    {
        T a = T.Parse(text, CultureInfo.InvariantCulture), w = a, sum = T.Zero;
        for (int j = 0; j < 40; j++) { sum += w; w *= T.One - a; }
        double half = Math.Log(0.5) / Math.Log(1 - double.CreateChecked(a));
        Console.WriteLine($"{typeof(T).Name,-9} alpha {text}: sum of 40 weights {double.CreateChecked(sum):0.0000}, half-life {half:0.0} steps");
    }
}
Weights<double>("0.1", "0.3", "0.7");
Weights<Decimal64>("0.1");
```

```text
Double    alpha 0.1: sum of 40 weights 0.9852, half-life 6.6 steps
Double    alpha 0.3: sum of 40 weights 1.0000, half-life 1.9 steps
Double    alpha 0.7: sum of 40 weights 1.0000, half-life 0.6 steps
Decimal64 alpha 0.1: sum of 40 weights 0.9852, half-life 6.6 steps
```

## Check

The sum of the first 40 weights must be $1-(1-\alpha)^{40}$.

```ndsharp
foreach (var a in new[] { 0.1, 0.3, 0.7 })
    Check(Abs(Enumerable.Range(0, 40).Sum(j => a * Math.Pow(1 - a, j)) - (1 - Math.Pow(1 - a, 40))) < 1e-12, "geometric sum");
Console.WriteLine("checked");
```

```text
checked
```

### Answer

No, if the series moves. With weights $\alpha(1-\alpha)^j$ the age at which a value counts half is 6.6 steps for $\alpha=0.1$, 1.9 for 0.3 and 0.6 for 0.7.

## Limits

Fading weights alone follow the level. A trend or a season needs more (4.4, 4.6).

## Exercises

1. What does $\alpha=1$ give?
2. Which $\alpha$ has a half-life of 10 steps?

### Solutions

1. The naive forecast.
2. $\alpha = 1-2^{-1/10} \approx 0.067$.

## Summary

- Recent values count more, geometrically.
- $\alpha$ sets how fast the past is forgotten.
