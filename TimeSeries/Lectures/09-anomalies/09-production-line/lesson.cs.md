# 9.9 A production line: three faults, three tools

**Question.** A jam, a worn bearing, overheating. Can one detector find all three?

**You need:** 9.3, 9.5, 9.6. **You get:** choosing the detector to match the fault.

## The idea

Rarely. Each fault has its own shape, and the detector follows the shape:

| Fault | Shape | Tool |
|---|---|---|
| jam | sudden peak of the motor current | robust z-score (9.3) |
| worn bearing | slow small rise of vibration | CUSUM (9.5) |
| overheating | temperature above a physical limit | threshold with hysteresis (9.6) |

The third is not statistics at all, and that is right: when the physics gives a limit, use it. A **stopped** motor is a known state, not an anomaly: its samples are replaced by the nominal value before scoring.

The scenario is the production line of [SignalLab](https://github.com/marcoparenzan/SignalLab), reduced to one hour of **simulated** data.

## The picture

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

double[] current = Column<double>("line.csv", 1), vibration = Column<double>("line.csv", 2), temperature = Column<double>("line.csv", 3),
    running = Column<double>("line.csv", 4), fault = Column<double>("line.csv", 7), t = Arange(3600);
NewFigure(9, 8);
Subplot(3, 1, 1); Plot(t, current, Blue, 0.8); Title("motor current, A");
Subplot(3, 1, 2); Plot(t, vibration, Green, 0.8); Title("vibration");
Subplot(3, 1, 3); Plot(t, temperature, Orange, 0.8); Title("temperature, °C"); XLabel("second");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
double[] load = current.Map(running, (v, r) => r == 0 ? 12.0 : v);
double[] level = vibration.Map(running, (v, r) => r == 0 ? 2.0 : v);
var jam = OutlierEvents.Hysteresis<double>(OutlierScores.RobustZScore<double>(load, 300, 60, 0.2, 6.0), 7, 3.5, 2, 4);
var bearing = OutlierEvents.Hysteresis<double>(OutlierScores.Cusum<double>(level, 2.0, 0.12, 1.5, 60.0), 25, 5, 3, 6);
var heat = OutlierEvents.Hysteresis<double>(temperature.Map(v => Math.Max(0, v - 60) / 3), 5, 10.0 / 3, 3, 6);
double[] Of(double kind) => fault.Map(f => f == kind ? 1.0 : 0.0);
foreach (var (name, events, kind) in new[] { ("jam", jam, 1.0), ("bearing", bearing, 2.0), ("overheating", heat, 3.0) })
{
    var truth = Runs(Of(kind));
    var spans = Spans(events);
    var r = OutlierEvents.Evaluate(spans, truth, 5);
    Console.WriteLine($"{name,-12} truth {Show(truth),-22} alarms {Show(spans),-22} precision {r.Precision:P0} recall {r.Recall:P0}");
}
```

```text
jam          truth 900-914 2400-2414      alarms 900-914 2400-2414      precision 100 % recall 100 %
bearing      truth 1400-2099              alarms 1633-2136              precision 100 % recall 100 %
overheating  truth 2750-3249              alarms 2981-3188              precision 100 % recall 100 %
```

## Check

The wrong tool: a robust z-score on the vibration.

```ndsharp
var wrong = OutlierEvents.Hysteresis<double>(OutlierScores.RobustZScore<double>(level, 300, 60, 0.05, 6.0), 7, 3.5, 2, 4);
var hit = OutlierEvents.Evaluate(Spans(wrong), Runs(Of(2)), 5);
Console.WriteLine($"z-score on the vibration: {wrong.Count} alarms, recall of the wear {hit.Recall:P0}");
Check(bearing.Count == 1 && jam.Count == 2 && heat.Count == 1, "one alarm per fault");
```

```text
z-score on the vibration: 0 alarms, recall of the wear 0 %
```

### Answer

Not one detector for all. Robust z on the load finds both jams exactly; CUSUM finds the wear, late by 233 s; the limit on temperature raises one alarm for the overheating. A z-score on the vibration raises **no** alarm at all: a slow rise is absorbed by its own baseline.

## Limits

The data are simulated by us, with faults of the shape the detectors expect: the results prove that the chain works, not that it will work on a real line. Parameters were chosen with the truth in sight.

## Exercises

1. A sensor that freezes on one value: which detector would see it?
2. Why is the stopped motor not an anomaly?

### Solutions

1. None of the three. A check for zero variance over a window is needed.
2. It is a known state of the machine, reported by the machine itself.

## Summary

- Match the detector to the shape of the fault.
- Use physical limits and known states.
