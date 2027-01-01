# 9.6 Hysteresis: one fault, one alarm

**Question.** The score hovers around the threshold and the operator gets fifty alarms. What to change?

**You need:** 9.3. **You get:** two thresholds and a minimum duration.

## The idea

Use **two thresholds** and a memory, as a thermostat does:

- raise the alarm after $n_{in}$ consecutive samples at or above **enter**;
- clear it after $n_{out}$ consecutive samples below **exit**, with exit < enter. $\tag{1}$

Between the two nothing changes. The result is a list of **events** with a start, an end and a peak, instead of a stream of flags. It is the events that people act on and that can be counted.

The price is delay: a larger $n_{in}$ means fewer false alarms and later ones.

## The picture

Temperature of the line. The score is the excess above 60 °C divided by 3: entering at 5 means above 75 °C, leaving at 3.33 means below 70 °C.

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

double[] temperature = Column<double>("line.csv", 3), t = Arange(3600);
double[] excess = temperature.Map(v => Math.Max(0, v - 60) / 3);
NewFigure(9, 4.5); Plot(t[2700..3300], temperature[2700..3300], Blue, 1);
Plot(t[2700..3300], t[2700..3300].Map(_ => 75.0), Orange, 1, "--", "enter"); Plot(t[2700..3300], t[2700..3300].Map(_ => 70.0), Green, 1, "--", "exit");
Legend("upper left"); XLabel("second"); YLabel("°C"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

One threshold against two.

```ndsharp
foreach (var (name, exit, nIn, nOut) in new[] { ("one threshold", 5.0, 1, 1), ("two thresholds", 10.0 / 3, 1, 1), ("with durations", 10.0 / 3, 3, 6) })
{
    var events = OutlierEvents.Hysteresis<double>(excess, 5, exit, nIn, nOut);
    Console.WriteLine($"{name,-15} {events.Count,2} alarms: " + string.Join(" ", events.Select(a => $"{a.Start}-{a.End}").Take(8)) + (events.Count > 8 ? " ..." : ""));
}
```

```text
one threshold   26 alarms: 2906-2906 2910-2910 2919-2919 2929-2929 2933-2934 2940-2941 2948-2948 2951-2952 ...
two thresholds   1 alarms: 2906-3184
with durations   1 alarms: 2981-3188
```

## Check

The trigger also works one sample at a time, as on a live stream, with the same result. In `float`.

```ndsharp
static void Live<T>() where T : IFloatingPointIeee754<T>
{
    T three = T.CreateChecked(3), sixty = T.CreateChecked(60);
    var trigger = new HysteresisTrigger<T>(T.CreateChecked(5), T.CreateChecked(10) / three, 3, 6);
    foreach (var v in Column<T>("line.csv", 3))
        if (trigger.Push(T.Max(T.Zero, v - sixty) / three) is { } closed)
            Console.WriteLine($"{typeof(T).Name}: alarm {closed.Start}-{closed.End}, peak {double.CreateChecked(closed.PeakScore) * 3 + 60:0.0} degrees at {closed.Peak}");
    Check(!trigger.Active, "cleared at the end");
}
Live<float>();
```

```text
Single: alarm 2981-3188, peak 81.5 degrees at 3116
```

### Answer

Two thresholds. With a single one at 75 °C the hovering temperature produces **26** alarms; leaving at 70 °C gives one, from 2906 to 3184. Asking for three samples to enter and six to leave also gives one, but starts at 2981, when the temperature is firmly above the limit: fewer doubts, a later warning.

## Limits

Thresholds, and above all durations, depend on the process and on the cost of being late. A score that drifts slowly between the two thresholds keeps an alarm open for a long time.

## Exercises

1. What happens if exit = enter?
2. Which parameter delays the start of an alarm?

### Solutions

1. It degenerates into a single threshold and chatters.
2. The number of samples required to enter, and the enter threshold itself.

## Summary

- Enter high, leave low, ask for persistence.
- Alarms become events.
