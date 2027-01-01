# 10.1 Why one number is not enough

**Question.** "Tomorrow: 512 kWh." How wrong can that be?

**You need:** 2.1, 2.7. **You get:** a forecast as a range of outcomes.

## The idea

A point forecast is the centre of a distribution that has been thrown away. Two forecasts of 512 can mean "between 505 and 519" or "between 400 and 620", and they call for different actions.

Three ways to keep the information:

- a **prediction interval**: a range that contains the outcome with a stated probability;
- **quantiles**: the value exceeded with probability 10 %, 1 %;
- a full **distribution** or a set of simulated futures.

The simplest source is the past: look at the errors the method made before, in a rolling origin (2.7), and assume the future ones are like them.

## The picture

Seasonal naive forecasts of the daily energy, and the errors from many origins.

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
var folds = RollingOrigin.Evaluate<double>(y, 365, 1, (train, h) => ReferenceForecasts.SeasonalNaive<double>(train, 7, h), 1, 0);
double[] errors = folds.Select(f => f.Actual[0] - f.Forecast[0]).ToArray();
NewFigure(9, 4.2); Plot(Arange(errors.Length), errors, Blue, 0.8); XLabel("origin"); YLabel("error, kWh"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

The quantiles of the errors give a range around the next forecast.

```ndsharp
static void Range<T>() where T : IFloatingPointIeee754<T>
{
    T[] y = Column<T>("energy.csv", 1);
    T[] errors = Enumerable.Range(365, y.Length - 365).Select(t => y[t] - y[t - 7]).ToArray();
    T point = y[^7];
    T low = point + SeriesStatistics.Quantile<T>(errors, T.Parse("0.1", CultureInfo.InvariantCulture));
    T high = point + SeriesStatistics.Quantile<T>(errors, T.Parse("0.9", CultureInfo.InvariantCulture));
    Console.WriteLine($"{typeof(T).Name,-9} forecast {double.CreateChecked(point):0.0}, 80 % range {double.CreateChecked(low):0.0} to {double.CreateChecked(high):0.0}");
}
Range<double>(); Range<Decimal64>();
```

```text
Double    forecast 691.7, 80 % range 663.2 to 722.9
Decimal64 forecast 691.7, 80 % range 663.2 to 722.9
```

## Check

Build the range from the first half of the errors, count how often the second half falls inside.

```ndsharp
int half = errors.Length / 2;
double a = SeriesStatistics.Quantile<double>(errors[..half], 0.1), b = SeriesStatistics.Quantile<double>(errors[..half], 0.9);
double inside = errors[half..].Count(e => e >= a && e <= b) / (double)(errors.Length - half);
Console.WriteLine($"{inside:P0} of the later errors inside the 80 % range");
Check(Abs(inside - 0.8) < 0.12, "close to 80 %");
```

```text
69 % of the later errors inside the 80 % range
```

### Answer

The number alone does not say. From the past errors, 80 % of the time the next value should be between 663 and 723 around a forecast of 692. Tested honestly, a range built on the first half of the errors caught only **69 %** of the later ones: the errors changed over the year, and a first interval is a first interval.

## Limits

Past errors describe the future only if the world behaves the same. An interval never contains the surprises that have never happened.

## Exercises

1. What does an 80 % interval promise?
2. Why are the errors of the fitted values too optimistic?

### Solutions

1. That in the long run 80 % of the outcomes fall inside such intervals.
2. The model was fitted to those values.

## Summary

- A forecast is a distribution.
- Past errors give a first interval.
