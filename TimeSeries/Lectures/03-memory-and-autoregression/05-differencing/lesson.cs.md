# 3.5 Differencing

**Question.** How many differences, and of which kind?

**You need:** 3.4. **You get:** how to remove trend and season, and when to stop.

## The idea

Taking **differences** turns levels into changes:

$$\nabla y_t = y_t - y_{t-1}, \qquad \nabla_m y_t = y_t - y_{t-m} \tag{1}$$

$\nabla$ removes a straight trend (it becomes a constant) and turns a walk into noise. $\nabla_m$ removes a season that repeats.

Too many differences do harm. Differencing white noise gives $e_t - e_{t-1}$, which has **twice** the variance and an artificial $r_1 = -0.5$. Two signs that you went too far: the variance rises, and the first autocorrelation becomes strongly negative.

A useful habit: difference as little as makes the series look stationary, season first.

## The picture

The **simulated** daily energy, then $\nabla_7$, then $\nabla\nabla_7$.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] y = Column<double>("energy.csv", 1);
double[] s = SeriesStatistics.Difference<double>(y, 7), both = SeriesStatistics.Difference<double>(s, 1);
NewFigure(9, 7);
Subplot(3, 1, 1); Plot(Arange(y.Length), y, Gray, 0.8); Title("y");
Subplot(3, 1, 2); Plot(Arange(s.Length), s, Blue, 0.8); Title("difference at lag 7");
Subplot(3, 1, 3); Plot(Arange(both.Length), both, Orange, 0.8); Title("then at lag 1");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
static void Report<T>(string name, T[] v) where T : IFloatingPointIeee754<T> =>
    Console.WriteLine($"{name,-22} variance {double.CreateChecked(SeriesStatistics.Autocovariance<T>(v, 0)[0]),8:0.0}   r1 = {double.CreateChecked(SeriesStatistics.Acf<T>(v, 1)[1]),6:0.000}");
double[] walk = Column<double>("walk.csv", 1), noise = Column<double>("noise.csv", 1);
Report("energy", y); Report("  lag 7", s); Report("  lag 7 then 1", both);
Report("walk", walk); Report("  one difference", SeriesStatistics.Difference<double>(walk, 1));
Report("noise", noise); Report("  one difference", SeriesStatistics.Difference<double>(noise, 1));
```

```text
energy                 variance   6087.7   r1 =  0.546
  lag 7                variance    446.8   r1 =  0.590
  lag 7 then 1         variance    362.6   r1 = -0.166
walk                   variance     61.2   r1 =  0.990
  one difference       variance      1.0   r1 = -0.000
noise                  variance      1.0   r1 = -0.019
  one difference       variance      2.0   r1 = -0.504
```

## Check

For noise the theory says: variance doubled, $r_1 = -0.5$.

```ndsharp
double[] dn = SeriesStatistics.Difference<double>(noise, 1);
double ratio = SeriesStatistics.Autocovariance<double>(dn, 0)[0] / SeriesStatistics.Autocovariance<double>(noise, 0)[0];
Console.WriteLine($"variance ratio {ratio:0.00}");
Check(Abs(ratio - 2) < 0.2 && Abs(SeriesStatistics.Acf<double>(dn, 1)[1] + 0.5) < 0.05, "over-differencing signature");
```

```text
variance ratio 2.04
```

### Answer

As few as do the job. For the energy series a seasonal difference takes the variance from 6087.7 to 446.8, and one more ordinary difference to 362.6. For the walk one difference is right (variance 1.0, $r_1$ near 0). Differencing noise doubles its variance and gives $r_1 = -0.504$: too many.

## Limits

A trend that bends, or a season that grows, is not removed completely. A logarithm first (1.3) often helps.

## Exercises

1. Expand $\nabla\nabla_7 y_t$ into values of $y$.
2. A forecast of $\nabla y$ is made. How is $y_{T+2}$ obtained?

### Solutions

1. $y_t - y_{t-1} - y_{t-7} + y_{t-8}$.
2. $\hat y_{T+2} = y_T + \widehat{\nabla y}_{T+1} + \widehat{\nabla y}_{T+2}$: the differences are added back one after another.

## Summary

- Differences remove walks, trends and repeating seasons.
- A negative $r_1$ and a larger variance mean one too many.
