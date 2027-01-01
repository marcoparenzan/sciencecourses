# 9.4 The seasonal score

**Question.** A load of 65 is normal at noon and alarming at 3 in the morning. How to tell?

**You need:** 9.3, 5.3. **You get:** anomalies in a daily pattern.

## The idea

Expect the **same phase of the previous cycles**:

$$\hat y_t = \mathrm{med}(y_{t-m},\, y_{t-2m},\, \dots,\, y_{t-cm}) \tag{1}$$

and score the residual $y_t-\hat y_t$ with median and MAD (9.3). The median over $c$ cycles means that one bad day does not spoil the expectation.

The first cycle has no expectation and scores zero. With only two previous cycles the median is their average, so an anomaly in one of them leaks half of itself into the expectation: a **ghost** can appear a day or two later.

## The picture

A **simulated** building, 96 samples a day: something stays on during the night of day 5, a plant stops at midday of day 6.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

// The runs of consecutive marked samples, as inclusive intervals.
static List<(double Start, double End)> Runs(double[] mark)
{
    var runs = new List<(double Start, double End)>();
    for (int i = 0; i < mark.Length; i++)
        if (mark[i] != 0 && (i == 0 || mark[i - 1] == 0))
        {
            int j = i;
            while (j + 1 < mark.Length && mark[j + 1] != 0) j++;
            runs.Add((i, j));
        }
    return runs;
}
static List<(double Start, double End)> Spans<T>(IEnumerable<OutlierEvent<T>> events) where T : IFloatingPointIeee754<T> =>
    events.Select(e => ((double)e.Start, (double)e.End)).ToList();
static string Show(IEnumerable<(double Start, double End)> spans) => string.Join(" ", spans.Select(s => $"{s.Start:0}-{s.End:0}"));
// The samples of y that are marked, drawn as dots over a signal.
static void Dots(double[] x, double[] y, double[] mark, string label)
{
    var keep = Enumerable.Range(0, y.Length).Where(i => mark[i] != 0).ToArray();
    Plot(keep.Select(i => x[i]).ToArray(), keep.Select(i => y[i]).ToArray(), Orange, 1, "o", label, 3);
}

double[] y = Column<double>("building.csv", 1), fault = Column<double>("building.csv", 2);
double[] day = Arange(672).Map(i => i / 96);
double[] score = OutlierScores.SeasonalScore<double>(y, 96, 3, 1.5);
NewFigure(9, 6);
Subplot(2, 1, 1); Plot(day, y, Blue, 1); Dots(day, y, fault, "truth"); Legend("upper left"); Title("load");
Subplot(2, 1, 2); Plot(day, score, Blue, 1); Plot(day, day.Map(_ => 6.0), Gray, 1, "--"); Plot(day, day.Map(_ => -6.0), Gray, 1, "--"); Title("seasonal score"); XLabel("day");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

Alarms with hysteresis 6 / 3 (lesson 9.6), and what a rolling z-score would have found.

```ndsharp
var alarms = Spans(OutlierEvents.Hysteresis<double>(score, 6, 3, 2, 3));
var truth = Runs(fault);
Console.WriteLine($"truth:    {Show(truth)}");
Console.WriteLine($"seasonal: {Show(alarms)}");
var result = OutlierEvents.Evaluate(alarms, truth, 2);
Console.WriteLine($"precision {result.Precision:P0}, recall {result.Recall:P0}");
var rolling = Spans(OutlierEvents.Hysteresis<double>(OutlierScores.RollingZScore<double>(y, 96), 6, 3, 2, 3));
Console.WriteLine($"rolling z: {(rolling.Count == 0 ? "no alarm" : Show(rolling))}");
```

```text
truth:    388-399 524-535
seasonal: 388-399 524-535
precision 100 %, recall 100 %
rolling z: 29-35
```

## Check

```ndsharp
Check(result.Recall == 1, "both faults found");
Check(score[..96].All(v => v == 0), "no score in the first day");
Console.WriteLine("checked");
```

```text
checked
```

### Answer

Compare with the same time of the previous days. Both faults are found exactly, with precision and recall of 100 %. A rolling z-score on the same series misses both and raises one alarm at samples 29-35, the ordinary morning rise of the first day.

## Limits

Holidays and weekends are different cycles: compare like with like (a period of one week, or a calendar). The method needs some clean cycles at the start.

## Exercises

1. Why a median over cycles and not a mean?
2. What happens after a permanent change of the daily shape?

### Solutions

1. One abnormal day would shift the mean; the median ignores it.
2. Alarms for about half of the remembered cycles, then the new shape is learnt.

## Summary

- Compare with the same time in earlier cycles.
- Median over cycles; watch for ghosts.
