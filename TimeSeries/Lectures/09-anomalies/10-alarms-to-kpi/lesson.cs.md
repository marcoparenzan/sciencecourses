# 9.10 From alarms to KPIs: downtime and OEE

**Question.** Three alarms in an hour. What did they cost?

**You need:** 9.9, 1.9. **You get:** the number the plant manager reads.

## The idea

An alarm is a means; the question of 1.9 is the end. For a machine the usual indicator is the **Overall Equipment Effectiveness**:

$$\mathrm{OEE} = \underbrace{\frac{\text{run time}}{\text{planned time}}}_{\text{availability}} \times \underbrace{\frac{\text{pieces made}}{\text{ideal rate}\times\text{run time}}}_{\text{performance}} \times \underbrace{\frac{\text{good pieces}}{\text{pieces made}}}_{\text{quality}} \tag{1}$$

The product equals good pieces divided by what an ideal machine would have made in the planned time. Each factor points to a different action: stops, slowness, scrap.

Alarms then **explain** the losses: how much of each is due to which fault.

## The picture

Good pieces accumulated, against the ideal line of one per second.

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

double[] running = Column<double>("line.csv", 4), pieces = Column<double>("line.csv", 5), good = Column<double>("line.csv", 6), fault = Column<double>("line.csv", 7), t = Arange(3600);
double total = 0;
double[] made = good.Map(g => total += g);
NewFigure(9, 4.5); Plot(t, t.Map(i => i + 1), Gray, 1, "--", "ideal"); Plot(t, made, Blue, 2, label: "good pieces"); Legend("upper left"); XLabel("second"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

Decimal types suit indicators that end up in reports.

```ndsharp
static void Oee<T>() where T : IFloatingPointIeee754<T>
{
    T Sum(T[] v) { T s = T.Zero; foreach (var x in v) s += x; return s; }
    T[] running = Column<T>("line.csv", 4), pieces = Column<T>("line.csv", 5), good = Column<T>("line.csv", 6);
    T planned = T.CreateChecked(running.Length), run = Sum(running), made = Sum(pieces), ok = Sum(good);
    T a = run / planned, p = made / run, q = ok / made;
    Console.WriteLine($"{typeof(T).Name,-9} availability {double.CreateChecked(a):P1}  performance {double.CreateChecked(p):P1}  quality {double.CreateChecked(q):P1}  OEE {double.CreateChecked(a * p * q):P1}");
    Check(T.Abs(a * p * q - ok / planned) < T.CreateChecked(1e-6), "product = good / ideal");
}
Oee<double>(); Oee<Decimal64>();
double[] stop = running.Map(r => 1 - r);
Console.WriteLine($"pieces lost: stops {stop.Sum():0}, reduced speed {Enumerable.Range(0, 3600).Sum(i => running[i] * (1 - pieces[i])):0}, scrap {pieces.Sum() - good.Sum():0}");
```

```text
Double    availability 91.7 %  performance 97.0 %  quality 98.3 %  OEE 87.4 %
Decimal64 availability 91.7 %  performance 97.0 %  quality 98.3 %  OEE 87.4 %
pieces lost: stops 300, reduced speed 100, scrap 54
```

## Check

Split the losses by the fault that was present, or that preceded a stop.

```ndsharp
double Lost(Func<int, bool> when) => Enumerable.Range(0, 3600).Where(when).Sum(i => 1 - good[i]);
double jam = Lost(i => (i >= 900 && i < 1095) || (i >= 2400 && i < 2535)), wear = Lost(i => i >= 1400 && i < 2100), heat = Lost(i => i >= 2750 && i < 3250);
double all = 3600 - good.Sum();
Console.WriteLine($"lost {all:0} good pieces: jams {jam:0}, worn bearing {wear:0}, overheating {heat:0}, other {all - jam - wear - heat:0}");
Check(jam > wear && jam > heat, "jams cost most");
```

```text
lost 454 good pieces: jams 330, worn bearing 76, overheating 27, other 21
```

### Answer

454 pieces. Availability 91.7 %, performance 97.0 %, quality 98.3 %, OEE 87.4 % (the same in `double` and `Decimal64`). Jams account for 330 of the lost pieces, the worn bearing for 76, overheating for 27: the jams are the first thing to fix, although the bearing was the hardest fault to detect.

## Limits

Here the fault intervals are the true ones; in a plant they come from the detectors and from people. Definitions of planned time and ideal rate vary and change the number a lot: state them with it.

## Exercises

1. Which factor does a preventive replacement of the bearing improve?
2. Is an OEE of 85 % good?

### Solutions

1. Performance.
2. It depends on the process and on the definitions; compare with the same machine over time.

## Summary

- Availability, performance, quality.
- Translate alarms into lost pieces.
