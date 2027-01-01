# 2.1 The last value

**Question.** When is "tomorrow will be like today" the best forecast there is?

**You need:** 1.4, 1.7. **You get:** the naive forecast and the series for which it is the best one.

## The idea

The **naive** forecast repeats the last value:

$$\hat y_{T+h|T} = y_T \tag{1}$$

For a random walk $y_{t} = y_{t-1}+e_t$ every future shock has mean zero, so $\mathrm E[y_{T+h}\mid y_1..y_T] = y_T$: nothing beats it. Its error at one step is the shock itself, with variance $\sigma^2$.

For white noise around a level, $y_t = \mu + e_t$, the same rule is poor. The error $y_{T+1}-y_T = e_{T+1}-e_T$ has variance $2\sigma^2$, while forecasting the mean of the past costs about $\sigma^2$. The naive forecast copies the last accident.

So the rule is not "simple therefore weak": it is optimal for one kind of series and wasteful for another. That is why it is the first **reference** every other method must beat.

## The picture

A **simulated** random walk and a **simulated** noise around 20, both with $\sigma=1$.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] walk = Column<double>("walk.csv", 1), noise = Column<double>("noise.csv", 1), t = Arange(500);
NewFigure(9, 6);
Subplot(2, 1, 1); Plot(t, walk, Blue, 1); Title("random walk");
Subplot(2, 1, 2); Plot(t, noise, Gray, 1); Title("noise around a level"); XLabel("t");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

One step ahead from every origin after the first 100 values: naive against the mean of the past.

```ndsharp
static (T Naive, T Mean) OneStep<T>(T[] y) where T : IFloatingPointIeee754<T>
{
    T naive = T.Zero, mean = T.Zero, sum = T.Zero;
    for (int i = 0; i < 100; i++) sum += y[i];
    for (int i = 100; i < y.Length; i++)
    {
        T last = y[i] - ReferenceForecasts.Naive<T>(y.AsSpan(0, i), 1)[0];
        T average = y[i] - sum / T.CreateChecked(i);
        naive += last * last;
        mean += average * average;
        sum += y[i];
    }
    T n = T.CreateChecked(y.Length - 100);
    return (T.Sqrt(naive / n), T.Sqrt(mean / n));
}
foreach (var (name, v) in new[] { ("walk", walk), ("noise", noise) })
{
    var (naive, mean) = OneStep(v);
    Console.WriteLine($"{name,-6} RMSE: naive {naive:0.000}   mean of the past {mean:0.000}");
}
var exact = OneStep(Column<Decimal64>("noise.csv", 1));
Console.WriteLine($"noise in Decimal64: naive {double.CreateChecked(exact.Naive):0.000}   mean {double.CreateChecked(exact.Mean):0.000}");
```

```text
walk   RMSE: naive 0.947   mean of the past 8.563
noise  RMSE: naive 1.409   mean of the past 0.989
noise in Decimal64: naive 1.409   mean 0.989
```

## Check

On the noise the ratio of the two errors must be near $\sqrt2 = 1.414$.

```ndsharp
var (n2, m2) = OneStep(noise);
Console.WriteLine($"ratio on the noise: {n2 / m2:0.000}");
Check(Abs(n2 / m2 - Math.Sqrt(2)) < 0.12, "close to the square root of two");
```

```text
ratio on the noise: 1.425
```

### Answer

When the series is a random walk: there the naive forecast has RMSE 0.947 against 8.563 for the mean of the past. On noise around a level it loses, 1.409 against 0.989, a ratio of 1.425, close to $\sqrt2$. `Decimal64` gives the same figures.

## Limits

Real series are rarely pure walks or pure noise. Most sit between the two, which is where smoothing (part 4) lives.

## Exercises

1. A walk with drift: is the naive forecast still unbiased?
2. What is the variance of the naive error $h$ steps ahead on a walk, and on noise?

### Solutions

1. No: it misses the drift, on average by $h\,d$ at $h$ steps.
2. Walk: $h\sigma^2$. Noise: $2\sigma^2$ at every $h$.

## Summary

- Naive: repeat the last value.
- Best for a random walk, twice the variance of the mean on noise.
- It is a reference, not a joke.
