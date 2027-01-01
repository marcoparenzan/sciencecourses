# 8.9 Cointegration: walks that stay together

**Question.** Two prices both wander. Are they tied to each other, or do they only look alike?

**You need:** 8.6, 3.4. **You get:** a test for a real tie between two trending series.

## The idea

Regressing one random walk on another finds relations that do not exist (8.6). Differencing cures that and throws away the **level** relation, which is sometimes the point.

Two series with a unit root are **cointegrated** (Engle and Granger, 1987) when a combination of them has none:

$$y_t - a - b\,x_t = u_t, \qquad u_t \text{ stationary} \tag{1}$$

The two wander anywhere, but not apart. The test has two steps:

1. estimate $a$, $b$ by least squares;
2. run an augmented Dickey-Fuller test (3.4) on the residuals $\hat u_t$.

Least squares chose the line that makes $\hat u$ look as stationary as possible, so the usual critical values are too generous. For two series they are **$-3.04$, $-3.34$, $-3.90$** at 10, 5 and 1 %.

## The picture

**Simulated**: $y = 5 + 0.8x + u$ with $u$ an AR(1); $z$ is a walk of its own.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] x = Column<double>("pair.csv", 1), y = Column<double>("pair.csv", 2), z = Column<double>("pair.csv", 3);
double[] t = Arange(x.Length);
NewFigure(9, 4); Plot(t, x, Gray, 1.2); Plot(t, y, Blue, 1.2); Plot(t, z, Orange, 1.2); Title("x grey, y blue, z orange"); XLabel("t"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

The two steps, for the pair $(y, x)$ and for the pair $(z, x)$.

```ndsharp
static void Test<T>() where T : IFloatingPointIeee754<T>
{
    T[] x = Column<T>("pair.csv", 1), y = Column<T>("pair.csv", 2), z = Column<T>("pair.csv", 3);
    foreach (var (name, series) in new[] { ("y on x", y), ("z on x", z) })
    {
        var r = Cointegration.EngleGranger<T>(series, x);
        Console.WriteLine($"{typeof(T).Name,-9} {name}: slope {double.CreateChecked(r.Slope):0.000}, ADF of the residuals {double.CreateChecked(r.Test.Statistic):0.00} (5 % value {double.CreateChecked(r.Test.Critical5):0.00})");
    }
}
Test<double>(); Test<Decimal64>();
var gap = Cointegration.EngleGranger<double>(y, x).Residuals;
var none = Cointegration.EngleGranger<double>(z, x).Residuals;
NewFigure(9, 5);
Subplot(2, 1, 1); Plot(t, gap, Blue, 1); Title("residuals of y on x");
Subplot(2, 1, 2); Plot(t, none, Orange, 1); Title("residuals of z on x"); XLabel("t");
ShowFigure();
```

```text
Double    y on x: slope 0.815, ADF of the residuals -5.36 (5 % value -3.34)
Double    z on x: slope 0.099, ADF of the residuals -2.47 (5 % value -3.34)
Decimal64 y on x: slope 0.815, ADF of the residuals -5.36 (5 % value -3.34)
Decimal64 z on x: slope 0.099, ADF of the residuals -2.47 (5 % value -3.34)
```

![Figure 2](lesson.cs_images/cell-006-1.png)

## Check

How often would two **independent** walks pass, with the right critical value and with the usual one?

```ndsharp
var random = new Random(9);
int right = 0, wrong = 0, trials = 500;
for (int i = 0; i < trials; i++)
{
    double[] a = Simulation.RandomWalk<double>(random, 200), b = Simulation.RandomWalk<double>(random, 200);
    double s = Cointegration.EngleGranger<double>(a, b).Test.Statistic;
    if (s < -3.34) right++;
    if (s < -2.86) wrong++;
}
Console.WriteLine($"independent walks called cointegrated: {100.0 * right / trials:0} % at -3.34, {100.0 * wrong / trials:0} % at -2.86");
Check(right < wrong && right / (double)trials < 0.1, "the right value keeps false findings near 5 %");
```

```text
independent walks called cointegrated: 4 % at -3.34, 15 % at -2.86
```

### Answer

The test separates them. For $y$ on $x$ the residuals give an ADF of $-5.36$, well beyond $-3.34$: **cointegrated**, with slope 0.815 against 0.8 in the recipe. For the independent walk $z$ it is $-2.47$: no tie. The stricter value matters: on 500 pairs of independent walks it calls 4 % cointegrated, the usual $-2.86$ calls 15 %.

## Limits

The test has little power when the gap returns slowly or the sample is short. It needs each series to have one unit root. With three or more series there can be several ties, and Johansen's method is used: it is not in this library.

## Exercises

1. Would the price of the same good in two nearby shops be cointegrated?
2. Is the result the same if $x$ is regressed on $y$?

### Solutions

1. Usually yes: a large difference would send buyers to one of them.
2. No: least squares in the other direction gives another line, and in short samples the conclusion can differ.

## Summary

- Cointegration: a stationary combination of two walks.
- Test the residuals with stricter critical values.
