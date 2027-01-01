# 1.10 Time stamps, regular and irregular sampling

**Question.** The methods say $t = 1, 2, 3$. The file says `2026-10-25T01:00:00Z`. What could go wrong?

**You need:** 1.1. **You get:** what "time" means in a file.

## The idea

A time stamp is a point in time written down. Three rules avoid most trouble:

- **store UTC** (the `Z`), show local time only to people: local clocks jump for daylight saving, so one local hour is missing in spring and one is repeated in autumn;
- a **regular** series has a constant step $\Delta t = t_i - t_{i-1}$; check it, do not assume it;
- an **irregular** series (events, sensors that report on change) needs methods that use $\Delta t$, or resampling first (1.12).

Lags in formulas count **samples**. "Lag 24" means a day only if every sample is one hour and none is missing.

## The picture

The differences between consecutive stamps of a **simulated** hourly meter that skips and repeats.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

static DateTime[] Stamps(string file) =>
    File.ReadLines(file).Skip(1).Select(line => DateTime.Parse(line.Split(',')[0], CultureInfo.InvariantCulture, DateTimeStyles.AdjustToUniversal | DateTimeStyles.AssumeUniversal)).ToArray();

DateTime[] time = Stamps("stamps.csv");
double[] value = Column<double>("stamps.csv", 1);
double[] step = Enumerable.Range(1, time.Length - 1).Select(i => (time[i] - time[i - 1]).TotalMinutes).ToArray();
NewFigure(9, 4.2); Plot(Arange(step.Length).Map(i => i + 1), step, Blue, 1, "o-", markerSize: 3); XLabel("row"); YLabel("minutes since the row before"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
Console.WriteLine($"{time.Length} rows from {time[0]:yyyy-MM-dd HH:mm} to {time[^1]:yyyy-MM-dd HH:mm} UTC");
Console.WriteLine($"expected rows on an hourly grid: {(time[^1] - time[0]).TotalHours + 1:0}");
for (int i = 1; i < time.Length; i++)
    if (step[i - 1] != 60) Console.WriteLine($"row {i}: step of {step[i - 1]:0} minutes, at {time[i]:dd HH:mm}");
```

```text
118 rows from 2026-10-23 00:00 to 2026-10-27 23:00 UTC
expected rows on an hourly grid: 120
row 30: step of 120 minutes, at 24 07:00
row 50: step of 0 minutes, at 25 02:00
row 71: step of 180 minutes, at 26 01:00
```

## Check

Remove repeated stamps, keeping the first; what remains on the hourly grid is the missing hours.

```ndsharp
var unique = time.Distinct().ToArray();
int missing = (int)(unique[^1] - unique[0]).TotalHours + 1 - unique.Length;
Console.WriteLine($"duplicates {time.Length - unique.Length}, missing hours {missing}");
Check(unique.Zip(unique.Skip(1)).All(p => p.Second > p.First), "strictly increasing");
```

```text
duplicates 1, missing hours 3
```

### Answer

Gaps and repeats. The file has 118 rows where an hourly grid needs 120: one row is delivered twice and three hours are missing, visible as steps of 120, 0 and 180 minutes. Counting rows as hours would shift everything after them.

## Limits

The Python twin reads the parts of the text, which works inside one month only; real code should use a date type. Clocks drift and devices are sometimes set wrongly; a stamp may mark the start or the end of the interval it measures. Ask which.

## Exercises

1. How many hours has a day when clocks go forward, in local time?
2. Two rows with the same stamp and different values: what would you do?

### Solutions

1. 23.
2. Find out why; keep a documented rule, such as the latest received, and log it.

## Summary

- UTC inside, local outside.
- Verify the step before counting lags.
