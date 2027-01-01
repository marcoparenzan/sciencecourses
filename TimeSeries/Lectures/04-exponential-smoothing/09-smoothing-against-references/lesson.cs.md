# 4.9 Smoothing against the reference forecasts

**Question.** Does smoothing earn its place?

**You need:** 4.8, 2.7. **You get:** an honest contest.

## The idea

Part 2 set the rule: a method stays only if it beats a simpler one **on the same unseen data**. Now the contest.

For a series with a season, the simple opponent is the seasonal naive; without one, the naive forecast and the mean. The method's parameters are estimated at each origin from its past only, or fixed beforehand.

A scaled view helps: report each error divided by that of the reference. Below 1, the method adds something.

## The picture

Rolling origin on the **simulated** daily energy: 14 days ahead, 26 origins.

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
Func<double[], int, double[]> reference = (p, h) => ReferenceForecasts.SeasonalNaive<double>(p, 7, h);
Func<double[], int, double[]> winters = (p, h) => ExponentialSmoothing.HoltWinters<double>(p, 7, 0.2, 0.01, 0.15, h, 0.98).Forecast;
var a = RollingOrigin.Evaluate<double>(y, 364, 14, reference, step: 14);
var b = RollingOrigin.Evaluate<double>(y, 364, 14, winters, step: 14);
double[] origin = a.Select(f => (double)f.Origin).ToArray();
NewFigure(9, 4.2); Plot(origin, a.Select(f => f.Mae).ToArray(), Orange, 2, "o-", "seasonal naive", 4);
Plot(origin, b.Select(f => f.Mae).ToArray(), Blue, 2, "o-", "Holt-Winters, damped", 4); XLabel("origin"); YLabel("MAE, kWh"); Legend("upper left"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
Console.WriteLine($"energy: Holt-Winters {b.Average(f => f.Mae):0.0}, seasonal naive {a.Average(f => f.Mae):0.0}, ratio {b.Average(f => f.Mae) / a.Average(f => f.Mae):0.00}, " +
    $"wins {a.Zip(b).Count(p => p.Second.Mae < p.First.Mae)} of {a.Length}");
double[] z = Column<double>("level.csv", 1);
double Score(Func<double[], int, double[]> m) => RollingOrigin.Evaluate<double>(z, 100, 1, m).Average(f => f.Mae);
Console.WriteLine($"level: simple smoothing {Score((p, h) => ExponentialSmoothing.Ses<double>(p, ExponentialSmoothing.FitSesAlpha<double>(p), h).Forecast):0.000}, " +
    $"naive {Score((p, h) => ReferenceForecasts.Naive<double>(p, h)):0.000}, mean {Score((p, h) => ReferenceForecasts.Mean<double>(p, h)):0.000}");
```

```text
energy: Holt-Winters 16.4, seasonal naive 18.7, ratio 0.88, wins 22 of 26
level: simple smoothing 3.122, naive 3.739, mean 4.751
```

## Check

The ratio must be below 1 for the method to be kept.

```ndsharp
Check(b.Average(f => f.Mae) < a.Average(f => f.Mae), "Holt-Winters earns its place here");
Console.WriteLine("checked");
```

```text
checked
```

### Answer

Here it does. On the energy data damped Holt-Winters has a MAE of 16.4 against 18.7 for the seasonal naive, ratio 0.88, winning 22 origins of 26. On the level series smoothing beats both the naive forecast and the mean: 3.12 against 3.74 and 4.75.

## Limits

Two series, both simulated and friendly to these methods. On a real series the ratio can be above 1, and then the reference is the answer.

## Exercises

1. Why estimate the parameters again at each origin?
2. Holt-Winters ignores the yearly wave of the energy data. Why does it still win?

### Solutions

1. Otherwise the parameters would have seen the values being forecast.
2. It averages many weeks instead of copying one, and its level follows the slow yearly movement.

## Summary

- Always run the reference on the same origins.
- Keep the method only if the ratio is clearly below 1.
