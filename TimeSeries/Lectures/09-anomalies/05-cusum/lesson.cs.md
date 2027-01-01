# 9.5 CUSUM: small shifts that add up

**Question.** A bearing wears slowly. No single reading is strange. How to notice?

**You need:** 9.3. **You get:** how to detect a slow drift.

## The idea

Page (1954). **Accumulate** the deviations from a target, ignoring small ones:

$$z_t = \frac{y_t-\mu_0}{\sigma}, \quad S^+_t = \max(0,\, S^+_{t-1} + z_t - k), \quad S^-_t = \max(0,\, S^-_{t-1} - z_t - k) \tag{1}$$

Alarm when a sum exceeds a threshold $h$. The **slack** $k$, often half the shift to detect in standard deviations, keeps noise from accumulating; a persistent shift of size $\delta>k$ grows by $\delta-k$ per step, so it is found after about $h/(\delta-k)$ samples.

A cap on the sums lets the alarm clear soon after the repair.

## The picture

Vibration of a **simulated** line: the wear starts at 1400 and is repaired at 2100. Target 2.0, $\sigma=0.12$, $k=1.5$, cap 60.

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

double[] vibration = Column<double>("line.csv", 2), running = Column<double>("line.csv", 4), t = Arange(3600);
double[] level = vibration.Map(running, (v, r) => r == 0 ? 2.0 : v);
double[] sum = OutlierScores.Cusum<double>(level, 2.0, 0.12, 1.5, 60.0);
NewFigure(9, 6);
Subplot(2, 1, 1); Plot(t, level, Blue, 0.8); Title("vibration");
Subplot(2, 1, 2); Plot(t, sum, Orange, 1.5); Plot(t, t.Map(_ => 25.0), Gray, 1, "--"); Title("CUSUM"); XLabel("second");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

Against a plain threshold on each reading at 3 and 4 standard deviations.

```ndsharp
var alarms = OutlierEvents.Hysteresis<double>(sum, 25, 5, 3, 6);
Console.WriteLine("CUSUM alarms: " + string.Join(" ", alarms.Select(a => $"{a.Start}-{a.End}")));
foreach (double k in new[] { 3.0, 4.0 })
{
    var over = Enumerable.Range(0, 3600).Where(i => (level[i] - 2.0) / 0.12 > k).ToArray();
    Console.WriteLine($"single readings above {k} sd: {over.Length}, of which outside the wear: {over.Count(i => i < 1400 || i >= 2100)}");
}
```

```text
CUSUM alarms: 1633-2136
single readings above 3 sd: 331, of which outside the wear: 5
single readings above 4 sd: 157, of which outside the wear: 0
```

## Check

The sums in `Decimal64` against `double`, and one alarm only, inside the wear.

```ndsharp
Decimal64[] d = OutlierScores.Cusum<Decimal64>(D(level), Decimal64.Parse("2.0", CultureInfo.InvariantCulture), Decimal64.Parse("0.12", CultureInfo.InvariantCulture), 1.5, 60.0);
double gap = d.Zip(sum, (a, b) => Math.Abs(double.CreateChecked(a) - b)).Max();
Console.WriteLine($"largest difference between Decimal64 and double: {gap:0.0e0}");
Check(alarms.Count == 1 && alarms[0].Start > 1400 && alarms[0].Start < 1900, "one alarm during the wear");
static Decimal64[] D(double[] v) => v.Select(x => Decimal64.CreateChecked(x)).ToArray();
```

```text
largest difference between Decimal64 and double: 5.1e-14
```

### Answer

Add up. The CUSUM raises a single alarm from 1633 to 2136: the wear starts at 1400, is detected after about four minutes while it is still growing, and the alarm clears 36 s after the repair. A threshold on single readings gives 331 crossings at 3 sd (five outside the wear): the information is there, but not as one alarm. `Decimal64` agrees with `double` to $10^{-13}$.

## Limits

The target and $\sigma$ must be known from a healthy period; if they are wrong, the sum runs away or never moves. CUSUM says that a shift happened, its start is earlier than the alarm.

## Exercises

1. Estimate the delay for a shift of 3 sd with $k=1.5$, $h=25$.
2. Why replace the stopped periods by the target?

### Solutions

1. $25/(3-1.5)\approx17$ samples.
2. A stopped motor has no vibration: it would look like a large downward shift.

## Summary

- Add up deviations beyond a slack.
- Finds small persistent shifts.
