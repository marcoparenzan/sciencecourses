# 9.1 What you did not expect

**Question.** The value 23 is high. Is it strange?

**You need:** 2.1, 4.2, 6.3. **You get:** anomaly = large residual from a model.

## The idea

It depends on what was **expected** at that moment. An anomaly is not a large value but a large **surprise**:

$$r_t = y_t - \hat y_t \tag{1}$$

Every method of this part is the same two steps: a way to compute the expected value $\hat y_t$, and a way to decide when $r_t$ is too large, usually a score in standard deviations, $s_t = r_t/\hat\sigma$.

Two rules throughout. The score must be **causal**: it uses only the past, because an alarm is needed now. And the model of "normal" should not learn from the anomaly itself.

## The picture

A **simulated** sensor with five isolated spikes and a plateau of 50 samples (orange: the truth, which real life does not give).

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
NewFigure(9, 4.5); Plot(t, y, Blue, 1); Dots(t, y, fault, "true anomalies"); Legend("upper left"); XLabel("t"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

Three ideas of "expected": the overall mean, the last value, an exponential smoothing.

```ndsharp
double mean = y.Average();
double[] fromMean = y.Map(v => v - mean);
double[] fromLast = t.Map(i => i == 0 ? 0 : y[(int)i] - y[(int)i - 1]);
double[] fromSmoothing = y.Map(ExponentialSmoothing.Ses<double>(y, 0.1, 1).Fitted, (v, f) => v - f);
foreach (var (name, r) in new[] { ("mean", fromMean), ("last value", fromLast), ("smoothing", fromSmoothing) })
{
    var quiet = Enumerable.Range(20, 580).Where(i => fault[i] == 0).Select(i => r[i]).ToArray();
    double sd = Math.Sqrt(quiet.Average(v => v * v));
    Console.WriteLine($"{name,-11} normal residual sd {sd:0.00}; spike at 300 is {Math.Abs(r[300]) / sd:0.0} sd, spike at 520 is {Math.Abs(r[520]) / sd:0.0} sd");
}
```

```text
mean        normal residual sd 2.26; spike at 300 is 0.5 sd, spike at 520 is 2.3 sd
last value  normal residual sd 0.85; spike at 300 is 6.2 sd, spike at 520 is 3.2 sd
smoothing   normal residual sd 0.69; spike at 300 is 7.3 sd, spike at 520 is 4.3 sd
```

## Check

The best expectation has the smallest normal residuals.

```ndsharp
double Sd(double[] r) => Math.Sqrt(Enumerable.Range(20, 580).Where(i => fault[i] == 0).Average(i => r[i] * r[i]));
Check(Sd(fromSmoothing) < Sd(fromMean) && Sd(fromSmoothing) < Sd(fromLast), "smoothing expects best");
Console.WriteLine("checked");
```

```text
checked
```

### Answer

Only compared with an expectation. Against the overall mean the spike at 300 is a mere 0.5 standard deviations, hidden inside the slow oscillation; against exponential smoothing it is 7.3. The better the expectation, the smaller the normal residuals (2.26, 0.85, 0.69) and the clearer the anomalies.

## Limits

The sd used here was computed on samples known to be normal: a luxury. The next lessons estimate the scale from the data, anomalies included.

## Exercises

1. Why can the overall mean not be used on live data?
2. Is a value that never changes an anomaly?

### Solutions

1. It uses the future.
2. It can be: a stuck sensor is surprising if noise is expected.

## Summary

- Anomaly = surprise, not size.
- Expected value + threshold on the residual.
