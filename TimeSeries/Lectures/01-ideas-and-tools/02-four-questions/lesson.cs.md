# 1.2 Four questions to ask a series

**Question.** What can we ask of a series, and what does each answer need?

**You need:** 1.1. **You get:** a map of the course.

## The idea

| Question | In words | What comes out | Where |
|---|---|---|---|
| **Forecast** | What comes next? | values for $t>n$, with a spread | parts 2, 4, 6, 7, 10 |
| **Outliers** | What does not fit? | a score for each $t$, then alarms | part 9 |
| **Correlation** | What moves with what, and how late? | a number per lag | parts 3, 8 |
| **Decomposition** | What is it made of? | trend, season, remainder | part 5 |

All four start from the same thought: split each value into what could be **expected** and what is **left**,

$$y_t = \hat y_t + e_t \tag{1}$$

A forecast is $\hat y_t$ computed from the past. An outlier is a large $e_t$. Correlation says which earlier values, of this or another series, help to build $\hat y_t$. A decomposition writes $\hat y_t$ as a sum of parts with names.

One rule separates honest from dishonest answers. A method is **causal** if its answer at $t$ uses only values up to $t$. Forecasts and live alarms must be causal. Describing the past need not be.

## The picture

20 weeks of **simulated** daily sales. One day is unusual.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();

// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] y = Column<double>("sales.csv", 1), day = Arange(y.Length);
NewFigure(9, 4.2); Plot(day, y, Gray, 1.5, "o-", markerSize: 3); XLabel("day"); YLabel("units sold"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

One short answer to each question. The methods are explained later.

### Forecast and correlation

```ndsharp
const int m = 7;
double[] next = ReferenceForecasts.SeasonalNaive<double>(y, m, 7);
Console.WriteLine("next week: " + string.Join(" ", next.Select(v => v.ToString("0"))));

double[] acf = SeriesStatistics.Acf<double>(SeriesStatistics.Difference<double>(y, 1), 10);
NewFigure(9, 4.2); Bar(Arange(acf.Length), acf, 0.4, Blue); XLabel("lag, days"); YLabel("autocorrelation of the daily changes"); ShowFigure();
```

```text
next week: 251 258 246 257 266 278 212
```

![Figure 2](lesson.cs_images/cell-006-1.png)

### Outliers

Each day is compared with the same weekday of the three weeks before.

```ndsharp
double[] score = OutlierScores.SeasonalScore<double>(y, m, cycles: 3);
int worst = Enumerable.Range(0, y.Length).MaxBy(t => Math.Abs(score[t]));
Console.WriteLine($"most unusual day: {worst}, score {score[worst]:0.0}");
```

```text
most unusual day: 100, score 8.6
```

### Decomposition

The trend is a 7-day centred average; the season is the average, weekday by weekday, of what remains. Part 5 does better (STL).

```ndsharp
static (T[] Trend, T[] Season, T[] Left) Split<T>(T[] v, int m) where T : IFloatingPointIeee754<T>
{
    int half = m / 2;
    var trend = v.Select((_, t) => t < half || t >= v.Length - half ? T.NaN : SeriesStatistics.Mean<T>(v.AsSpan(t - half, m))).ToArray();
    var phase = Enumerable.Range(0, m).Select(p => SeriesStatistics.Mean<T>(
        Enumerable.Range(0, v.Length).Where(t => t % m == p && !T.IsNaN(trend[t])).Select(t => v[t] - trend[t]).ToArray())).ToArray();
    var level = SeriesStatistics.Mean<T>(phase);
    var season = v.Select((_, t) => phase[t % m] - level).ToArray();
    return (trend, season, v.Select((x, t) => x - trend[t] - season[t]).ToArray());
}
var (trend, season, rest) = Split<double>(y, m);
double[] inner = day[3..^3];
NewFigure(9, 7);
Subplot(3, 1, 1); Plot(inner, trend[3..^3], Blue, 2); Title("trend");
Subplot(3, 1, 2); Plot(day, season, Green, 1); Title("season");
Subplot(3, 1, 3); Plot(inner, rest[3..^3], Orange, 1, "o-", markerSize: 3); Title("remainder"); XLabel("day");
ShowFigure();
```

![Figure 3](lesson.cs_images/cell-010-1.png)

## Check

Trend, season and remainder must add back to the data, in any number type.

```ndsharp
static double Gap<T>(string file, int m) where T : IFloatingPointIeee754<T>
{
    T[] v = Column<T>(file, 1);
    var (t, s, r) = Split<T>(v, m);
    return Enumerable.Range(m / 2, v.Length - m + 1).Max(i => double.CreateChecked(T.Abs(t[i] + s[i] + r[i] - v[i])));
}
Console.WriteLine($"largest gap: double {Gap<double>("sales.csv", m):0.0e0}, Decimal64 {Gap<Decimal64>("sales.csv", m):0.0e0}");
Check(Gap<double>("sales.csv", m) < 1e-9, "the parts add back");
```

```text
largest gap: double 2.8e-14, Decimal64 0.0e0
```

### Answer

Each question is a different use of "expected plus left over". The forecast repeats the last week; the scan finds day 100, the one that was made unusual; the autocorrelation peaks at lag 7, the weekly pattern; trend, season and remainder add back to the data.

## Limits

Each answer here is the simplest possible one. The seasonal score estimates its spread from a handful of past residuals, so it is nervous: ordinary days can score high. And the unusual day leaks into the moving average: the step in the trend around day 100 is not in the data, it is one value of 60 extra units spread over seven days.

## Exercises

1. Which of the four computations on this page are causal?
2. Change the unusual day: is the forecast of next week affected?

### Solutions

1. The forecast and the seasonal score. The trend is a centred average, which reads three days ahead, and the autocorrelation was computed once on the whole series.
2. No: the seasonal naive forecast copies days 133 to 139, and the unusual day is 100. Had it fallen in the last week, it would have been copied into the forecast.

## Summary

- Expected part plus what is left: $y_t = \hat y_t + e_t$.
- Forecast, outliers, correlation and decomposition are four uses of that split.
- A live answer must be causal.
