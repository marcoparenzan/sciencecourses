# 5.4 STL

**Question.** What if the shape of the season drifts over the years?

**You need:** 5.3, 5.2. **You get:** a season that may change slowly.

## The idea

**STL**, seasonal and trend decomposition using LOESS (Cleveland and others, 1990), alternates two smoothings:

1. subtract the current trend;
2. smooth **each position of the cycle** as its own series (all Januaries, all Februaries …) with LOESS of span $n_s$;
3. remove from that the slow level that leaked in, which leaves the season;
4. subtract the season and smooth the rest with LOESS: the new trend.

A small $n_s$ lets the season change quickly; a very large one keeps it almost fixed, as in the classical method. Unlike 5.2 it gives values at both ends.

## The picture

STL of the **simulated** daily energy with period 7.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

static void Panels(double[] x, params (string Name, double[] Values, string Color)[] parts)
{
    NewFigure(9, 2.2 * parts.Length);
    for (int i = 0; i < parts.Length; i++) { Subplot(parts.Length, 1, i + 1); Plot(x, parts[i].Values, parts[i].Color, 1); Title(parts[i].Name); }
    ShowFigure();
}
// Centred moving average of period m (a 2×m average when m is even). NaN where the window does not fit.
static T[] Centred<T>(T[] v, int m) where T : IFloatingPointIeee754<T>
{
    int half = m / 2;
    var result = Enumerable.Repeat(T.NaN, v.Length).ToArray();
    for (int t = half; t < v.Length - half; t++)
    {
        T sum = T.Zero;
        for (int i = -half; i <= half; i++) sum += m % 2 == 0 && Math.Abs(i) == half ? v[t + i] / T.CreateChecked(2) : v[t + i];
        result[t] = sum / T.CreateChecked(m);
    }
    return result;
}

double[] y = Column<double>("energy.csv", 1), t = Arange(728);
var d = Stl.Decompose<double>(y, 7, seasonalSpan: 13);
Panels(t, ("data", y, Gray), ("trend", d.Trend, Blue), ("season", d.Seasonal, Green), ("remainder", d.Remainder, Orange));
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

On the monthly series: what the span of the season does.

```ndsharp
static void Spans<T>(int span) where T : IFloatingPointIeee754<T>
{
    T[] v = Column<T>("season.csv", 1);
    var d = Stl.Decompose<T>(v, 12, seasonalSpan: span);
    double rest = Math.Sqrt(d.Remainder.Average(r => Math.Pow(double.CreateChecked(r), 2)));
    var july = Enumerable.Range(0, 12).Select(year => double.CreateChecked(d.Seasonal[12 * year + 6])).ToArray();
    Console.WriteLine($"{typeof(T).Name,-9} span {span,3}: remainder RMS {rest:0.00}; July from {july.Min():0.0} to {july.Max():0.0} over the years");
}
Spans<double>(7); Spans<double>(13); Spans<double>(101); Spans<Decimal64>(13);
```

```text
Double    span   7: remainder RMS 2.17; July from 23.1 to 26.2 over the years
Double    span  13: remainder RMS 2.52; July from 22.7 to 25.2 over the years
Double    span 101: remainder RMS 2.60; July from 23.4 to 25.7 over the years
Decimal64 span  13: remainder RMS 2.52; July from 22.7 to 25.2 over the years
```

## Check

A line plus a fixed season must leave no remainder.

```ndsharp
double[] shape = [-3, 1, 4, -2];
double[] exact = Arange(48).Map(i => 10 + 0.5 * i + shape[(int)i % 4]);
var e = Stl.Decompose<double>(exact, 4, seasonalSpan: 101);
Console.WriteLine($"largest remainder {e.Remainder.Max(Math.Abs):0.0e0}");
Check(e.Remainder.Max(Math.Abs) < 1e-6, "exact");
```

```text
largest remainder 3.3e-14
```

### Answer

STL lets it. A seasonal span of 7 lets July range from 23.1 to 26.2 and leaves a smaller remainder (2.17) than 13 or 101 (2.52, 2.60). The series was built with a **fixed** season, so that movement is noise taken for change.

## Limits

Additive only (take logarithms first for the other case), one season, and several knobs. The true season here was fixed: any variation STL finds is noise.

## Exercises

1. Why does a small $n_s$ give a smaller remainder, and why is that no proof of a better split?
2. What is the period of the energy data for its yearly wave?

### Solutions

1. It has more freedom to absorb noise into the season. A smaller training remainder proves nothing (2.6).
2. 365.25 days.

## Summary

- Smooth each position of the cycle on its own.
- The seasonal span says how fast the season may change.
