# 10.3 Intervals that grow with the horizon

**Question.** Is the interval twenty steps ahead as wide as the one for tomorrow?

**You need:** 10.2, 7.4. **You get:** why the far future is wider.

## The idea

No: errors accumulate. For an ARIMA written as $y_t = \sum_j \psi_j e_{t-j}$ the $h$-step error has

$$\sigma_h = \sigma\sqrt{\psi_0^2+\psi_1^2+\dots+\psi_{h-1}^2} \tag{1}$$

- for a **stationary** model the $\psi_j$ fade and $\sigma_h$ levels off at the spread of the series;
- for a **random walk** all $\psi_j=1$ and $\sigma_h = \sigma\sqrt h$: it grows for ever.

For simple benchmarks the rules are short: naive $\sigma\sqrt h$, seasonal naive $\sigma\sqrt{k}$ with $k$ the number of seasons ahead.

A fan chart shows several levels at once.

## The picture

The ARIMA(1,1,1) of 7.4 with 50 %, 80 % and 95 % intervals.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] y = Column<double>("integrated.csv", 1);
var model = ArimaEstimation.Fit<double>(y, 1, 1, 1).Model;
double[] forecast = model.Forecast(y, 30), se = Intervals.ArimaStandardErrors(model, 30);
double[] x = Arange(30).Map(i => i + 400);
NewFigure(9, 4.5); Plot(Arange(100).Map(i => i + 300), y[300..], Gray, 1);
foreach (double level in new[] { 0.95, 0.8, 0.5 })
{
    var band = Intervals.Normal<double>(forecast, se, level);
    FillBetween(x, band.Lower, band.Upper, Blue, 0.18);
}
Plot(x, forecast, Blue, 2); XLabel("t"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
foreach (int h in new[] { 1, 5, 10, 30 }) Console.WriteLine($"h = {h,2}: forecast {forecast[h - 1]:0.0}, sigma {se[h - 1]:0.00}, ratio to one step {se[h - 1] / se[0]:0.0}");
```

```text
h =  1: forecast 314.3, sigma 0.98, ratio to one step 1.0
h =  5: forecast 312.9, sigma 5.23, ratio to one step 5.3
h = 10: forecast 312.7, sigma 8.89, ratio to one step 9.1
h = 30: forecast 312.7, sigma 17.20, ratio to one step 17.6
```

## Check

Simulate many futures of a random walk and compare their spread with $\sqrt h$.

```ndsharp
var random = new Random(6);
var ends = Enumerable.Range(0, 4000).Select(_ => Simulation.RandomWalk<double>(random, 25)[^1]).ToArray();
double sd = Math.Sqrt(ends.Average(v => v * v));
Console.WriteLine($"spread after 25 steps {sd:0.00}, square root of 25 = 5");
Check(Abs(sd - 5) < 0.2, "square root law");
```

```text
spread after 25 steps 4.89, square root of 25 = 5
```

### Answer

Far wider. One step ahead $\sigma$ is 0.98; five steps 5.2, thirty steps 17: errors of an integrated series accumulate, faster than $\sqrt h$ at first because of the memory in the differences. This fit has no drift term, so its forecast is flat (compare 7.4).

## Limits

Formula (1) treats the parameters and the model as known: real intervals should be wider still, and those from software are usually too narrow at long horizons.

## Exercises

1. What is $\sigma_h$ for white noise around a mean?
2. For an AR(1) with $\phi=0.8$, what does $\sigma_h/\sigma$ tend to?

### Solutions

1. Constant, the standard deviation of the series.
2. $1/\sqrt{1-0.64}=1.67$.

## Summary

- Uncertainty accumulates.
- It levels off only for stationary series.
