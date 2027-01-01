# 9.7 Precision and recall of events

**Question.** Is threshold 3 better than 4?

**You need:** 9.6. **You get:** how to say whether a detector is good.

## The idea

With a known truth, count **events**, not samples:

$$\text{precision} = \frac{\text{alarms that match a real fault}}{\text{alarms}}, \qquad \text{recall} = \frac{\text{real faults found}}{\text{real faults}} \tag{1}$$

An alarm matches a fault if they overlap, within a tolerance. Counting samples would reward long faults and punish a correct alarm that closes early.

Raising the threshold trades recall for precision. Which matters more is a question about **costs**: a missed fire against an unneeded inspection. A single number such as $F_1 = 2PR/(P+R)$ hides that choice.

## The picture

Precision and recall of the frozen median detector for thresholds from 2 to 8.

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
var truth = Runs(fault);
double[] thresholds = Arange(25).Map(i => 2 + i * 0.25);
(double P, double R) At(double k)
{
    var score = OutlierScores.RobustZScore<double>(y, 60, 20, 0.3, 4.0);
    var r = OutlierEvents.Evaluate(Spans(OutlierEvents.Hysteresis<double>(score, k, k / 2, 1, 3)), truth, 2);
    return (r.Precision, r.Recall);
}
NewFigure(9, 4.2); Plot(thresholds, thresholds.Map(k => At(k).P), Blue, 2, label: "precision"); Plot(thresholds, thresholds.Map(k => At(k).R), Orange, 2, label: "recall");
Legend("lower right"); XLabel("enter threshold"); YLim(0, 1.05); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
Console.WriteLine($"{truth.Count} real faults: {Show(truth)}");
foreach (double k in new[] { 2.0, 3.0, 4.0, 6.0 })
{
    var (p, r) = At(k);
    Console.WriteLine($"enter {k}: precision {p:P0}, recall {r:P0}");
}
```

```text
5 real faults: 80-80 170-171 300-300 400-449 520-520
enter 2: precision 28 %, recall 100 %
enter 3: precision 62 %, recall 100 %
enter 4: precision 100 %, recall 100 %
enter 6: precision 100 %, recall 80 %
```

## Check

The conventions at the edges: no alarms gives precision 1 and recall 0.

```ndsharp
var none = OutlierEvents.Evaluate([], truth);
Check(none.Precision == 1 && none.Recall == 0, "silence is precise and useless");
Console.WriteLine($"no alarms: precision {none.Precision:P0}, recall {none.Recall:P0}");
```

```text
no alarms: precision 100 %, recall 0 %
```

### Answer

It depends on the costs. At threshold 2 every fault is found but only 28 % of the alarms are real; at 3, 62 %; at 4 both figures are 100 % on this data; at 6 precision stays 100 % and one fault in five is lost.

## Limits

The truth here is invented with the data. In a plant it comes from maintenance logs, which are incomplete and imprecise in time. A threshold tuned on the same faults it is judged on will disappoint on new ones (2.8).

## Exercises

1. How can a detector reach 100 % recall trivially?
2. Why a tolerance?

### Solutions

1. One alarm covering the whole series.
2. Detection and truth rarely start and end on the same sample.

## Summary

- Judge alarms as events.
- The threshold is a choice about costs.
