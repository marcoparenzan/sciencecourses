# 9.8 Anomalies from forecast errors

**Question.** We have good forecasting models. Can they detect?

**You need:** 9.3, 6.3, 7.7. **You get:** the model as a detector.

## The idea

Yes: the one-step **innovations** of a well fitted model are white noise when all is normal (7.7), so

$$s_t = \frac{y_t - \hat y_{t|t-1}}{\sqrt{S_t}} \tag{1}$$

is a standard score, with $S_t$ given by the filter (6.3). The model handles trends, memory and seasons; the score only looks at what is left.

One precaution: an anomalous value must **not update** the state, or the model chases the fault. With the Kalman filter this is easy: treat it as missing (6.6), predict, and wait. The variance then grows, which in time lets a true new level back in.

## The picture

A local level filter on the sensor, which gates out measurements more than 4 standard deviations away.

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
var filter = KalmanFilter.LocalLevel<double>(0.01, 0.25, y[0], 1);
double[] score = new double[600], expected = new double[600];
for (int i = 0; i < 600; i++)
{
    filter.Predict();
    expected[i] = filter.State[0];
    double s = filter.Covariance[0, 0] + 0.25;
    score[i] = (y[i] - expected[i]) / Math.Sqrt(s);
    filter.Update(Math.Abs(score[i]) > 4 ? double.NaN : y[i]);
}
NewFigure(9, 6);
Subplot(2, 1, 1); Plot(t, y, Gray, 1, label: "data"); Plot(t, expected, Blue, 1.8, label: "expected"); Legend("upper left");
Subplot(2, 1, 2); Plot(t, score, Blue, 1); Plot(t, t.Map(_ => 4.0), Gray, 1, "--"); Plot(t, t.Map(_ => -4.0), Gray, 1, "--"); Title("innovation score"); XLabel("t");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
var truth = Runs(fault);
var alarms = Spans(OutlierEvents.Hysteresis<double>(score, 4, 2, 1, 3));
var result = OutlierEvents.Evaluate(alarms, truth, 2);
Console.WriteLine($"truth:  {Show(truth)}\nalarms: {Show(alarms)}\nprecision {result.Precision:P0}, recall {result.Recall:P0}");
```

```text
truth:  80-80 170-171 300-300 400-449 520-520
alarms: 80-83 170-171 300-300 400-451 520-520
precision 100 %, recall 100 %
```

## Check

On the quiet samples the score should behave like a standard normal variable.

```ndsharp
var quiet = Enumerable.Range(20, 580).Where(i => fault[i] == 0 && (i < 449 || i > 480)).Select(i => score[i]).ToArray();
double sd = Math.Sqrt(quiet.Average(v => v * v));
Console.WriteLine($"standard deviation of the score on normal samples {sd:0.00}");
Check(sd > 0.6 && sd < 1.5, "close to 1");
```

```text
standard deviation of the score on normal samples 1.03
```

### Answer

Yes. The filter finds all five faults with no false alarm, and on normal samples its score has standard deviation 1.03: a properly scaled score. The state is not updated by rejected values, so the plateau does not become the expectation.

## Limits

The variances here were chosen by hand from the noise of the sensor; estimate them on healthy data (6.7). Gating can reject a real change of regime for a long time.

## Exercises

1. Why not update with the anomalous value?
2. Where does the threshold 4 come from, and what false alarm rate does it imply for normal data?

### Solutions

1. The expectation would follow the fault and hide it.
2. From normal tails: $P(|Z|>4)\approx6\cdot10^{-5}$, about one false flag in 16,000 samples.

## Summary

- Innovations of a good model are the natural score.
- Do not let the fault teach the model.
