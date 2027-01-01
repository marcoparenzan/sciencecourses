# 1.3 Trend, season, noise: adding or multiplying

**Question.** The yearly swing grows as the level grows. What is the right way to split such a series?

**You need:** 1.2, the logarithm. **You get:** additive and multiplicative models.

## The idea

A **trend** $T_t$ is the slow movement of the level. A **season** $S_t$ is a pattern that repeats with a **known, fixed** period $m$. A **cycle** is a rise and fall with no fixed period. The **noise** $R_t$ is what has no pattern left.

Two ways to combine them:

$$\text{additive: } y_t = T_t + S_t + R_t \qquad\qquad \text{multiplicative: } y_t = T_t \cdot S_t \cdot R_t \tag{1}$$

In the additive model a summer is "30 units more". In the multiplicative one it is "25 % more", so the swing grows with the level. For positive values the logarithm turns the second into the first:

$$\log y_t = \log T_t + \log S_t + \log R_t \tag{2}$$

## The picture

Ten years of **simulated** monthly values, as they are and on a logarithmic scale.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();

// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] y = Column<double>("monthly.csv", 1), month = Arange(y.Length);
NewFigure(9, 6);
Subplot(2, 1, 1); Plot(month, y, Blue, 1.5); Title("y");
Subplot(2, 1, 2); Plot(month, y.Map(Math.Log), Purple(), 1.5); Title("log y"); XLabel("month");
ShowFigure();
static string Purple() => "#8250c4";
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

Measure the swing of each year as highest minus lowest value.

```ndsharp
static T[] YearlySwing<T>(T[] v) where T : IFloatingPointIeee754<T> =>
    v.Chunk(12).Select(year => year.Aggregate(T.Max) - year.Aggregate(T.Min)).ToArray();

static void Report<T>() where T : IFloatingPointIeee754<T>
{
    T[] raw = Column<T>("monthly.csv", 1);
    T[] a = YearlySwing<T>(raw), b = YearlySwing<T>(raw.Select(T.Log).ToArray());
    Console.WriteLine(string.Create(CultureInfo.InvariantCulture,
        $"{typeof(T).Name,-9} swing, last year / first: raw {double.CreateChecked(a[^1] / a[0]):0.00}, log {double.CreateChecked(b[^1] / b[0]):0.00}"));
}
Report<float>(); Report<double>(); Report<Decimal32>(); Report<Decimal64>();
```

```text
Single    swing, last year / first: raw 3.28, log 1.08
Double    swing, last year / first: raw 3.28, log 1.08
Decimal32 swing, last year / first: raw 3.28, log 1.08
Decimal64 swing, last year / first: raw 3.28, log 1.08
```

## Check

The trend was built as a rise of 1 % a month. On the logarithm that is a straight line with slope $\log 1.01$: the average yearly step of $\log y$ must be close to $12\log 1.01$.

```ndsharp
double[] yearly = y.Map(Math.Log).Chunk(12).Select(year => year.Average()).ToArray();
double step = (yearly[^1] - yearly[0]) / (yearly.Length - 1);
Console.WriteLine($"average yearly step of log y: {step:0.0000}; 12 log 1.01 = {12 * Math.Log(1.01):0.0000}");
Check(Abs(step - 12 * Math.Log(1.01)) < 0.005, "the trend is recovered");
```

```text
average yearly step of log y: 0.1189; 12 log 1.01 = 0.1194
```

### Answer

Multiplicatively, or by taking the logarithm first. On the raw values the swing of the last year is 3.28 times that of the first; on the logarithm it is 1.08 times, practically constant, and an additive split then makes sense. Here the answer does not depend on the number type.

## Limits

The logarithm needs positive values. Zeros and negative values ask for another transform (lesson 1.12) or for a model with multiplicative parts (4.7).

## Exercises

1. A model $y_t = T_t\,S_t + R_t$ has a season in percent and noise in units. Does the logarithm make it additive?
2. A forecast made on $\log y$ is turned back with the exponential. Is it the mean of $y$ or the median?

### Solutions

1. No: $\log(T_tS_t + R_t)$ does not split into a sum.
2. If the errors of $\log y$ are symmetric, $\exp$ of the forecast is the **median** of $y$. The mean is larger: lesson 1.7.

## Summary

- Constant swing: add. Swing proportional to the level: multiply, or take the logarithm and add.
- A season has a fixed period; a cycle does not.
