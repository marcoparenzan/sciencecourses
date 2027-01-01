# 9.11 A photovoltaic plant, end to end

**Question.** Clouds make the current jump all day. How to see a fault behind them?

**You need:** 9.3, 9.6, 9.7, 8.8. **You get:** from physics to alarms to lost energy.

## The idea

Do not look at the current: look at the current **compared with what the sun should give**. A panel model is a regression on an external variable (8.8):

$$\hat I_t = 0.04\,G_t\cdot 0.97, \qquad r_t = I_t - \hat I_t \tag{1}$$

with $G_t$ the measured irradiance. Clouds move $I$ and $\hat I$ together and vanish from $r$. What remains is noise, unless something is wrong:

- **arcing** at a connector: erratic drops;
- one **string of four lost**: the current falls by a quarter.

Then score $r$ with median and MAD and a frozen baseline, and make events with hysteresis. This is the chain of [SignalLab](https://github.com/marcoparenzan/SignalLab) on three **simulated** days.

## The picture

The current, and the residual.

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

double[] irradiance = Column<double>("pv.csv", 1), current = Column<double>("pv.csv", 2), fault = Column<double>("pv.csv", 3);
double[] hours = Arange(2160).Map(i => i / 60);
double[] residual = current.Map(irradiance, (i, g) => i - 0.04 * g * 0.97);
NewFigure(9, 6);
Subplot(2, 1, 1); Plot(hours, current, Blue, 0.8); Dots(hours, current, fault, "true faults"); Legend("upper left"); Title("DC current, A");
Subplot(2, 1, 2); Plot(hours, residual, Gray, 0.8); Dots(hours, residual, fault, "true faults"); Title("current minus model"); XLabel("hour of daylight, three days");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

The parameters of SignalLab: window 120, at least 30 samples, floor 0.2 A, freeze above 6; enter 7, leave 3.5, clear after 4.

```ndsharp
var truth = Runs(fault);
List<(double, double)> Detect(double[] signal, double floor) =>
    Spans(OutlierEvents.Hysteresis<double>(OutlierScores.RobustZScore<double>(signal, 120, 30, floor, 6.0), 7, 3.5, 1, 4));
var onResidual = Detect(residual, 0.2);
var onCurrent = Detect(current, 0.2);
foreach (var (name, alarms) in new[] { ("residual", onResidual), ("raw current", onCurrent) })
{
    var r = OutlierEvents.Evaluate(alarms, truth, 3);
    Console.WriteLine($"{name,-12} {alarms.Count,3} alarms, precision {r.Precision:P0}, recall {r.Recall:P0}");
}
Console.WriteLine($"truth:  {Show(truth)}\nalarms: {Show(onResidual)}");
```

```text
residual       4 alarms, precision 100 %, recall 100 %
raw current    0 alarms, precision 100 %, recall 0 %
truth:  1020-1064 1820-1909
alarms: 1022-1024 1032-1042 1047-1063 1820-1909
```

## Check

The KPI: energy lost, as the integral of the shortfall during the alarms, at a nominal 600 V.

```ndsharp
double lost = onResidual.Sum(a => Enumerable.Range((int)a.Item1, (int)(a.Item2 - a.Item1) + 1).Sum(i => Math.Max(0, -residual[i]))) * 600 / 60 / 1000;
double real = Enumerable.Range(0, 2160).Where(i => fault[i] != 0).Sum(i => Math.Max(0, -residual[i])) * 600 / 60 / 1000;
double produced = current.Sum() * 600 / 60 / 1000;
Console.WriteLine($"lost in the alarms {lost:0.0} kWh, during the true faults {real:0.0} kWh, produced {produced:0} kWh");
Check(OutlierEvents.Evaluate(onResidual, truth, 3).Recall == 1, "both faults found");
```

```text
lost in the alarms 8.3 kWh, during the true faults 8.3 kWh, produced 474 kWh
```

### Answer

Subtract what the sun explains. On the raw current the detector raises **no** alarm; on the residual it finds both faults without false ones. The arcing appears as three alarms (1022-1024, 1032-1042, 1047-1063) for one fault, the lost string as one. The shortfall during the alarms is 8.3 kWh out of 474 kWh produced.

## Limits

The panel model has its true coefficient, because we wrote the simulator: a real one is estimated, and drifts with temperature and dirt. A fault present from the first day would be learnt as normal by any baseline.

## Exercises

1. Why would dirt on the panels escape this detector?
2. What would you show the technician together with the alarm?

### Solutions

1. Dirt grows slowly and the baseline adapts to it; the model has to be checked against a clean reference.
2. Time, residual, irradiance, the lost power, and what is usual for that kind of shape.

## Summary

- Remove what is explained, score what is left.
- Physics + robust statistics + hysteresis + a KPI.
