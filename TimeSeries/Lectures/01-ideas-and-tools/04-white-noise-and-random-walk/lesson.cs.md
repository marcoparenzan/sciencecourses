# 1.4 Chance in time: white noise and random walk

**Question.** What is the difference between noise that stays put and noise that wanders away?

**You need:** 1.1. **You get:** stationarity and the two reference processes.

## The idea

**White noise** $e_t$: mean zero, the same variance $\sigma^2$ at all times, no correlation between different times. Nothing in its past helps.

A **random walk** adds the shocks up:

$$y_t = y_{t-1} + e_t = \sum_{s=1}^{t} e_s \qquad (y_0 = 0) \tag{1}$$

The shocks are uncorrelated, so their variances add:

$$\mathrm{Var}(y_t) = \sum_{s=1}^{t} \mathrm{Var}(e_s) = t\,\sigma^2 \tag{2}$$

The spread grows without limit, as $\sqrt t$. A process is **(weakly) stationary** if its mean and variance do not depend on $t$ and $\mathrm{Cov}(y_t, y_{t+k})$ depends only on the lag $k$. White noise is stationary; the random walk is not. Its **differences** $y_t - y_{t-1} = e_t$ are.

## The picture

100 **simulated** series of 200 shocks with $\sigma=1$, and their running sums.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();

// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

static T[] Walk<T>(T[] shocks) where T : IFloatingPointIeee754<T>
{
    var path = new T[shocks.Length];
    T sum = T.Zero;
    for (int t = 0; t < shocks.Length; t++) { sum += shocks[t]; path[t] = sum; }
    return path;
}
double[][] noise = Enumerable.Range(0, 100).Select(i => Column<double>("shocks.csv", i)).ToArray();
double[][] walks = noise.Select(Walk<double>).ToArray();
double[] time = Arange(200).Map(t => t + 1);
NewFigure(9, 6);
Subplot(2, 1, 1); Plot(time, noise[0], Gray, 1); Title("one white noise");
Subplot(2, 1, 2); foreach (var walk in walks.Take(30)) Plot(time, walk, Blue, 0.6);
Plot(time, time.Map(t => 2 * Math.Sqrt(t)), Orange, 2, label: "plus and minus 2 sqrt(t)"); Plot(time, time.Map(t => -2 * Math.Sqrt(t)), Orange, 2);
Title("30 random walks"); XLabel("t"); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

Equation (2) is about many possible histories at one instant. Here we have 100 of them.

```ndsharp
foreach (int t in new[] { 10, 50, 100, 200 })
{
    double[] at = walks.Select(walk => walk[t - 1]).ToArray();
    double variance = SeriesStatistics.Autocovariance<double>(at, 0)[0];
    Console.WriteLine($"t = {t,3}: variance over the 100 walks {variance,6:0.0}   (theory {t})");
}
```

```text
t =  10: variance over the 100 walks    8.8   (theory 10)
t =  50: variance over the 100 walks   52.2   (theory 50)
t = 100: variance over the 100 walks  106.5   (theory 100)
t = 200: variance over the 100 walks  255.8   (theory 200)
```

The **Ljung-Box** test asks whether the first $h$ autocorrelations are, together, compatible with zero. A small p-value says they are not.

```ndsharp
static void Test<T>(string name, T[] v) where T : IFloatingPointIeee754<T>
{
    var (q, df, p) = SeriesStatistics.LjungBox<T>(v, 10);
    Console.WriteLine(string.Create(CultureInfo.InvariantCulture, $"{name,-12} {typeof(T).Name,-9} Q = {double.CreateChecked(q),8:0.0}  p = {double.CreateChecked(p):0.000}"));
}
Test("noise", noise[0]);
Test("walk", walks[0]);
Test("differences", SeriesStatistics.Difference<double>(walks[0], 1));
Test("noise", Column<Decimal64>("shocks.csv", 0));
```

```text
noise        Double    Q =      9.3  p = 0.506
walk         Double    Q =   1470.3  p = 0.000
differences  Double    Q =     10.4  p = 0.406
noise        Decimal64 Q =      9.3  p = 0.506
```

## Check

Differencing a walk must give the shocks back.

```ndsharp
double[] back = SeriesStatistics.Difference<double>(walks[0], 1);
double gap = back.Map(noise[0][1..], (a, b) => Math.Abs(a - b)).Max();
Console.WriteLine($"largest gap: {gap:0.0e0}");
Check(gap < 1e-12, "differences are the shocks");
```

```text
largest gap: 1.6e-15
```

### Answer

White noise keeps the same spread at all times; the walk's variance grows with $t$. The 100 histories give 8.8, 52.2, 106.5 and 255.8 where theory says 10, 50, 100 and 200: a variance estimated from 100 values easily misses by 15 % and now and then by more. Ljung-Box accepts the noise ($p=0.51$), rejects the walk, and accepts the walk's differences.

## Limits

With one series and no other histories, a short random walk and a stationary series with long memory look alike. Tests of stationarity (lesson 3.4) help and can be wrong.

## Exercises

1. What is the best forecast of a random walk $h$ steps ahead, and how wide is its spread?
2. Add a constant $d$ to every shock. What are the mean and variance of $y_t$?

### Solutions

1. The last value $y_T$: the future shocks have mean zero. The variance of the error is $h\sigma^2$, so the spread grows as $\sqrt h$.
2. A **walk with drift**: $\mathrm E[y_t] = td$, variance still $t\sigma^2$.

## Summary

- White noise has no memory; a random walk forgets nothing.
- $\mathrm{Var}(y_t) = t\sigma^2$ for the walk.
- Differencing turns a walk into noise.
