# 9.3 Median, MAD and a frozen baseline

**Question.** How to measure "normal" with values that include the abnormal?

**You need:** 9.2. **You get:** a detector that anomalies cannot easily poison.

## The idea

Replace mean and standard deviation by the **median** and the **median absolute deviation**:

$$s_t = \frac{y_t - \mathrm{med}}{1.4826\cdot \mathrm{MAD}}, \qquad \mathrm{MAD} = \mathrm{med}\,|y_i - \mathrm{med}| \tag{1}$$

The factor makes the scale equal to the standard deviation for normal data. Up to **half** of the window can be anything without moving the estimate much.

Two more guards, both used in SignalLab. A **floor** on the scale, so that a flat signal does not give enormous scores for tiny changes. And a **frozen baseline**: samples scoring above a limit do not enter the window, so a long fault does not become normal. If it lasts a whole window, it is accepted as a new level.

## The picture

Same window and threshold as 9.2, without and with freezing above 4.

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
double[] plain = OutlierScores.RobustZScore<double>(y, 60, 20, 0.3);
double[] frozen = OutlierScores.RobustZScore<double>(y, 60, 20, 0.3, 4.0);
NewFigure(9, 6);
Subplot(2, 1, 1); Plot(t, plain, Blue, 1); Plot(t, t.Map(_ => 4.0), Gray, 1, "--"); Plot(t, t.Map(_ => -4.0), Gray, 1, "--"); Title("median and MAD");
Subplot(2, 1, 2); Plot(t, frozen, Green, 1); Plot(t, t.Map(_ => 4.0), Gray, 1, "--"); Plot(t, t.Map(_ => -4.0), Gray, 1, "--"); Title("with a frozen baseline"); XLabel("t");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
foreach (var (name, s) in new[] { ("rolling z", OutlierScores.RollingZScore<double>(y, 60)), ("median/MAD", plain), ("frozen", frozen) })
{
    int hit = Enumerable.Range(0, 600).Count(i => fault[i] != 0 && Math.Abs(s[i]) > 4);
    int false_ = Enumerable.Range(0, 600).Count(i => fault[i] == 0 && Math.Abs(s[i]) > 4);
    Console.WriteLine($"{name,-11} anomalous samples flagged {hit,2} of {fault.Count(f => f != 0)}, false flags {false_}");
}
```

```text
rolling z   anomalous samples flagged  9 of 55, false flags 0
median/MAD  anomalous samples flagged 23 of 55, false flags 0
frozen      anomalous samples flagged 55 of 55, false flags 17
```

## Check

Robustness: one absurd value moves the mean of a window a lot, the median almost not at all. In `Decimal64`.

```ndsharp
static void Robust<T>() where T : IFloatingPointIeee754<T>
{
    T[] window = Column<T>("sensor.csv", 1)[200..261];
    double Median(T[] v) { var s = v.Order().ToArray(); return double.CreateChecked(s[s.Length / 2]); }
    double Mean(T[] v) => v.Average(x => double.CreateChecked(x));
    var dirty = (T[])window.Clone(); dirty[0] = T.CreateChecked(1000);
    Console.WriteLine($"{typeof(T).Name}: mean moves {Mean(dirty) - Mean(window):0.00}, median moves {Median(dirty) - Median(window):0.00}");
    Check(Math.Abs(Median(dirty) - Median(window)) < 0.5, "median is robust");
}
Robust<Decimal64>();
```

```text
Decimal64: mean moves 16.06, median moves 0.00
```

### Answer

With statistics that ignore extremes, and by not learning from what was flagged. Of the 55 anomalous samples the rolling z-score flags 9, median and MAD 23, the frozen baseline all 55. The price in this run: 17 normal samples flagged too, because a baseline that stops updating falls behind the slow movement of the signal.

## Limits

The frozen baseline can lock out a real change of level for a whole window. A drifting signal makes the median lag behind, and a freeze can then feed itself. The floor is a choice in the units of the signal.

## Exercises

1. Where does 1.4826 come from?
2. What is the MAD of a window where more than half the values are equal?

### Solutions

1. For normal data MAD $\approx0.6745\,\sigma$, and $1/0.6745=1.4826$.
2. Zero: hence the floor.

## Summary

- Median and MAD resist anomalies.
- Do not learn from what you flagged.
