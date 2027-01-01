# 1.1 What makes data a time series

**Question.** What do we lose if we shuffle the rows of a table of measurements?

**You need:** mean and variance. **You get:** the idea of a process in time, used by the whole course.

## The idea

A **time series** is a list of values indexed by time, $y_1, y_2, \dots, y_n$. The index is not a label: it says which value came **before** which.

The theory reads the list as **one outcome of a random process** $\{Y_t\}$: a family of random variables, one for each instant. Had the world run again we would have seen another list. The process is described by

$$\mu_t = \mathrm E[Y_t], \qquad \gamma(t,s) = \mathrm{Cov}(Y_t, Y_s) \tag{1}$$

In most statistics the observations are **independent**, so $\gamma(t,s)=0$ for $t\ne s$ and their order carries nothing. In a time series $\gamma(t,s)\ne0$: the past says something about the future. Forecasting lives on that.

We have only one outcome, so we must assume that something stays the same as time passes, and estimate it from different stretches of the one list. That assumption, **stationarity**, is lesson 1.4.

## The picture

200 days of a **simulated** temperature, and the same 200 numbers in random order.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();

// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] y = Column<double>("temperature.csv", 1), mixed = Column<double>("temperature.csv", 2), day = Arange(y.Length);
NewFigure(9, 6);
Subplot(2, 1, 1); Plot(day, y, Blue, 1); YLabel("degrees"); Title("in time order");
Subplot(2, 1, 2); Plot(day, mixed, Gray, 1); YLabel("degrees"); XLabel("day"); Title("shuffled");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

Three summaries that ignore the order, and one that does not: the **lag-1 autocorrelation**, the correlation of each value with the one before,

$$\rho_1 = \frac{\sum_{t=2}^{n} (y_t-\bar y)(y_{t-1}-\bar y)}{\sum_{t=1}^{n} (y_t-\bar y)^2} \tag{2}$$

```ndsharp
// Generic math: one method for every IEEE 754 type, binary or decimal.
static void Describe<T>(string name, T[] v) where T : IFloatingPointIeee754<T>
{
    T mean = SeriesStatistics.Mean<T>(v);
    T variance = SeriesStatistics.Autocovariance<T>(v, 0)[0];
    T max = v.Aggregate(T.Max);
    T rho1 = SeriesStatistics.Acf<T>(v, 1)[1];
    Console.WriteLine(string.Create(CultureInfo.InvariantCulture,
        $"{name,-9} {typeof(T).Name,-9} mean {double.CreateChecked(mean):0.000}  variance {double.CreateChecked(variance):0.000}  max {double.CreateChecked(max):0.00}  rho1 {double.CreateChecked(rho1):0.000}"));
}

Describe("in order", y);
Describe("shuffled", mixed);
Describe("in order", Column<Decimal64>("temperature.csv", 1));
```

```text
in order  Double    mean 21.478  variance 5.555  max 27.35  rho1 0.891
shuffled  Double    mean 21.478  variance 5.555  max 27.35  rho1 -0.019
in order  Decimal64 mean 21.478  variance 5.555  max 27.35  rho1 0.891
```

## Check

Equation (2), written out, must give what the library gives. And shuffling must leave mean and variance as they were.

```ndsharp
static T Rho1<T>(T[] v) where T : IFloatingPointIeee754<T>
{
    T mean = v.Aggregate(T.Zero, (sum, x) => sum + x) / T.CreateChecked(v.Length);
    T top = T.Zero, bottom = T.Zero;
    for (int t = 0; t < v.Length; t++)
    {
        bottom += (v[t] - mean) * (v[t] - mean);
        if (t > 0) top += (v[t] - mean) * (v[t - 1] - mean);
    }
    return top / bottom;
}
Check(Abs(Rho1<double>(y) - SeriesStatistics.Acf<double>(y, 1)[1]) < 1e-12, "formula and library agree");
Check(Abs(SeriesStatistics.Mean<double>(y) - SeriesStatistics.Mean<double>(mixed)) < 1e-9, "same mean");
Console.WriteLine("checked");
```

```text
checked
```

### Answer

The order, and with it everything a forecast can use. Mean, variance and largest value do not move; $\rho_1$ falls from 0.891 to $-0.019$. Two tables with the same rows can be two different series.

## Limits

Equation (2) sees only straight-line dependence between neighbours. A series can depend on its past in curved ways, or at a distance (a week, a year), with $\rho_1$ near zero.

## Exercises

1. Reverse the series in time. What happens to mean, variance and $\rho_1$?
2. Take the values two days apart, $y_1, y_3, y_5, \dots$ Is $\rho_1$ larger or smaller?

### Solutions

```ndsharp
Describe("reversed", y.Reverse().ToArray());
Describe("every 2nd", y.Where((_, t) => t % 2 == 0).ToArray());
```

```text
reversed  Double    mean 21.478  variance 5.555  max 27.35  rho1 0.891
every 2nd Double    mean 21.525  variance 5.496  max 26.80  rho1 0.761
```

1. Nothing changes, not even $\rho_1$: the neighbouring pairs are the same, read the other way. Correlation does not know the direction of time.
2. Smaller, 0.761: neighbours in the new list are two days apart, and memory fades with distance.

## Summary

- A time series is data whose order carries information.
- It is read as one outcome of a random process.
- Shuffling keeps the distribution of the values and destroys the dependence between them.
