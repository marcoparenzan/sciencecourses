# 1.12 Resampling and aggregation

**Question.** Hourly data, daily decisions. How to pass from one to the other?

**You need:** 1.10. **You get:** changing the time step without fooling yourself.

## The idea

**Aggregating** to a longer step needs a rule that respects the quantity:

| Quantity | Rule |
|---|---|
| a flow or count (energy, pieces) | **sum** |
| a state (temperature, level) | **mean**, or the last value |
| a risk (peak current) | **max** |

Aggregation removes noise and also everything faster than the new step: the daily season disappears from daily data. Going the other way, to a shorter step, creates no information.

Taking one sample in $k$ instead of averaging can create false slow oscillations (**aliasing**).

## The picture

Eight weeks of **simulated** hourly load, and the daily mean and maximum.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] y = Column<double>("hourly.csv", 1);
double[] day = Arange(56);
double[] mean = day.Map(d => y[((int)d * 24)..((int)d * 24 + 24)].Average());
double[] max = day.Map(d => y[((int)d * 24)..((int)d * 24 + 24)].Max());
double[] noon = day.Map(d => y[(int)d * 24 + 12]);
NewFigure(9, 6);
Subplot(2, 1, 1); Plot(Arange(1344).Map(h => h / 24), y, Blue, 0.8); Title("hourly");
Subplot(2, 1, 2); Plot(day, mean, Blue, 2, label: "daily mean"); Plot(day, max, Orange, 2, label: "daily max"); Plot(day, noon, Gray, 1, label: "only the value at noon"); Legend("upper right"); XLabel("day");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

What happens to the memory at one day and one week.

```ndsharp
var hourly = SeriesStatistics.Acf<double>(y, 24);
var daily = SeriesStatistics.Acf<double>(mean, 7);
Console.WriteLine($"hourly series: r1 = {hourly[1]:0.00}, r12 = {hourly[12]:0.00}, r24 = {hourly[24]:0.00}");
Console.WriteLine($"daily means:   r1 = {daily[1]:0.00}, r7 = {daily[7]:0.00}");
```

```text
hourly series: r1 = 0.95, r12 = -0.40, r24 = 0.78
daily means:   r1 = 0.32, r7 = 0.87
```

## Check

Sums are preserved by aggregation, in decimal arithmetic exactly.

```ndsharp
static void Totals<T>() where T : IFloatingPointIeee754<T>
{
    T[] v = Column<T>("hourly.csv", 1);
    T all = T.Zero, byDay = T.Zero;
    foreach (var x in v) all += x;
    for (int d = 0; d < 56; d++) { T s = T.Zero; for (int h = 0; h < 24; h++) s += v[d * 24 + h]; byDay += s; }
    Console.WriteLine($"{typeof(T).Name,-9} total {all}, sum of daily totals {byDay}, equal: {all == byDay}");
}
Totals<double>(); Totals<float>(); Totals<Decimal64>();
```

```text
Double    total 134390.5619999999, sum of daily totals 134390.56199999998, equal: False
Single    total 134390.53, sum of daily totals 134390.55, equal: False
Decimal64 total 134390.5620, sum of daily totals 134390.5620, equal: True
```

### Answer

Choose the rule from the quantity. Hourly load remembers one day before ($r_{24}=0.78$); daily means remember the week ($r_7=0.87$) and the daily cycle is gone. Totals agree exactly only in decimal arithmetic: `double` and `float` differ in the last digits.

## Limits

Days, weeks and months have different lengths: compare monthly totals with care, or use means per day. Aggregate first and you may never see the anomaly of 9.4.

## Exercises

1. Which rule for the level of a tank? For litres pumped?
2. Why does the noon value alone hide the weekend less than it hides the night?

### Solutions

1. Mean or last value; sum.
2. At noon weekends and weekdays differ, while nothing is known about the other 23 hours.

## Summary

- Sum flows, average states, take maxima for risks.
- Aggregation loses the faster patterns.
