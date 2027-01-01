# 9.2 Rolling z-score

**Question.** Compare each value with the recent past. What can go wrong?

**You need:** 9.1, 1.4. **You get:** the simplest live detector, and how it fails.

## The idea

Take the mean and standard deviation of the previous $w$ samples, the present one excluded:

$$s_t = \frac{y_t - \bar y_{t-w..t-1}}{\mathrm{sd}_{t-w..t-1}} \tag{1}$$

Flag $|s_t|>k$, with $k$ from 3 to 5. It adapts to slow changes and needs no model.

Its weakness is **masking**. A spike that enters the window inflates both the mean and, much more, the standard deviation: the next anomaly, even a large one, looks ordinary. And a long anomaly becomes the new normal within $w$ samples.

## The picture

Window 60, threshold 4.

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

double[] y = Column<double>("sensor.csv", 1), fault = Column<double>("sensor.csv", 2), t = Arange(600);
double[] score = OutlierScores.RollingZScore<double>(y, 60);
NewFigure(9, 6);
Subplot(2, 1, 1); Plot(t, y, Blue, 1); Dots(t, y, fault, "truth"); Legend("upper left");
Subplot(2, 1, 2); Plot(t, score, Blue, 1); Plot(t, t.Map(_ => 4.0), Gray, 1, "--"); Plot(t, t.Map(_ => -4.0), Gray, 1, "--"); Title("score"); XLabel("t");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
int[] flagged = Enumerable.Range(0, 600).Where(i => Math.Abs(score[i]) > 4).ToArray();
Console.WriteLine("flagged samples: " + string.Join(" ", flagged));
Console.WriteLine($"scores of the pair 170, 171: {score[170]:0.0}, {score[171]:0.0}");
Console.WriteLine($"plateau: first sample {score[400]:0.0}, tenth {score[409]:0.0}, last {score[449]:0.0}");
Console.WriteLine($"spike at 520, after the plateau entered the window: {score[520]:0.0}");
```

```text
flagged samples: 80 170 171 300 400 401 402 403 520
scores of the pair 170, 171: -6.8, -4.2
plateau: first sample 6.4, tenth 2.1, last 0.9
spike at 520, after the plateau entered the window: 6.2
```

## Check

The score is causal: computed on the first 300 samples only, it does not change.

```ndsharp
double[] partial = OutlierScores.RollingZScore<double>(y[..300], 60);
Check(partial.SequenceEqual(score[..300]), "causal");
Console.WriteLine("causal");
```

```text
causal
```

### Answer

The anomalies enter the baseline. The window of 60 finds the isolated spikes but only the first four samples of the plateau of 50: by the tenth the score is 2.1 and at the end 0.9. In the pair at 170, 171 the second scores lower (−4.2 against −6.8) because the first already widened the window.

## Limits

Assumes a roughly normal and locally stable signal. Trends inflate the standard deviation; seasons need 9.4.

## Exercises

1. What is the effect of a very short window?
2. Why exclude the present value from the window?

### Solutions

1. Noisy estimates of mean and spread, many false alarms.
2. It would pull the mean towards itself and inflate the spread.

## Summary

- Simple, adaptive, causal.
- Anomalies poison its own baseline.
