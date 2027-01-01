# 9.12 EWMA: a chart for small drifts

**Question.** A filling machine drifts by less than one standard deviation. Which chart notices first?

**You need:** 9.5, 4.2. **You get:** a chart between the single value and the cumulative sum.

## The idea

A **Shewhart chart** looks at one value and alarms beyond $\pm3\sigma$: good for jumps, almost blind to small shifts. **CUSUM** (9.5) accumulates deviations. In between, the **exponentially weighted moving average** (Roberts, 1959), the smoothing of 4.2 used as an alarm:

$$z_t = \lambda y_t + (1-\lambda) z_{t-1}, \qquad z_0 = \mu_0 \tag{1}$$

With the machine in order,

$$\operatorname{sd}(z_t) = \sigma\sqrt{\frac{\lambda}{2-\lambda}\left(1-(1-\lambda)^{2t}\right)} \tag{2}$$

and the alarm is raised when $|z_t-\mu_0|$ passes $L$ of these. Small $\lambda$: long memory, small shifts. $\lambda = 1$ is the Shewhart chart. A chart is judged by its **average run length**: samples until an alarm, long when nothing happened, short when something did.

## The picture

**Simulated** pack weights, target 500 g, standard deviation 2 g. From pack 150 the mean is 1.2 g higher.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] y = Column<double>("filling.csv", 1);
double[] t = Arange(y.Length);
NewFigure(9, 3.6); Plot(t, y, Gray, 1); Plot([150.0, 150.0], [494.0, 506.0], Orange, 1.5); XLabel("pack"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

Three charts on the same data, each in its own units, with its alarm limit. Target and $\sigma$ are the ones declared for the machine.

```ndsharp
static void Charts<T>() where T : IFloatingPointIeee754<T>
{
    T[] y = Column<T>("filling.csv", 1);
    T target = T.CreateChecked(500), sigma = T.CreateChecked(2);
    foreach (var (name, score, limit) in new[] {
        ("Shewhart", OutlierScores.Ewma<T>(y, target, sigma, 1.0), 3.0),
        ("EWMA 0.2", OutlierScores.Ewma<T>(y, target, sigma, 0.2), 2.86),
        ("CUSUM", OutlierScores.Cusum<T>(y, target, sigma, 0.5), 4.77) })
    {
        int before = Enumerable.Range(0, 150).Count(i => Math.Abs(double.CreateChecked(score[i])) > limit);
        int after = Enumerable.Range(150, 150).Where(i => Math.Abs(double.CreateChecked(score[i])) > limit).DefaultIfEmpty(-1).First();
        Console.WriteLine($"{typeof(T).Name,-9} {name}: samples in alarm before the change {before}, first alarm after it {(after < 0 ? "never" : $"pack {after}")}");
    }
}
Charts<double>(); Charts<Decimal64>();
NewFigure(9, 7.5); int panel = 1;
foreach (var (name, score, limit) in new[] { ("Shewhart", OutlierScores.Ewma<double>(y, 500, 2, 1.0), 3.0), ("EWMA 0.2", OutlierScores.Ewma<double>(y, 500, 2, 0.2), 2.86), ("CUSUM", OutlierScores.Cusum<double>(y, 500, 2, 0.5), 4.77) })
{
    Subplot(3, 1, panel++); Plot(t, score, Blue, 1); Plot(t, t.Map(_ => limit), Gray, 1, "--"); Plot(t, t.Map(_ => -limit), Gray, 1, "--"); Title(name);
}
ShowFigure();
```

```text
Double    Shewhart: samples in alarm before the change 0, first alarm after it pack 185
Double    EWMA 0.2: samples in alarm before the change 1, first alarm after it pack 167
Double    CUSUM: samples in alarm before the change 0, first alarm after it pack 167
Decimal64 Shewhart: samples in alarm before the change 0, first alarm after it pack 185
Decimal64 EWMA 0.2: samples in alarm before the change 1, first alarm after it pack 167
Decimal64 CUSUM: samples in alarm before the change 0, first alarm after it pack 167
```

![Figure 2](lesson.cs_images/cell-006-1.png)

## Check

One series proves little. The average run length over many simulated ones, with no shift and with a shift of $0.6\sigma$.

```ndsharp
static double RunLength(Func<double[], double[]> chart, double limit, double shift, int seed)
{
    var random = new Random(seed);
    double total = 0;
    for (int trial = 0; trial < 300; trial++)
    {
        double[] e = Enumerable.Range(0, 3000).Select(_ => shift + Simulation.StandardNormal(random)).ToArray();
        int first = Array.FindIndex(chart(e), v => Math.Abs(v) > limit);
        total += first < 0 ? e.Length : first + 1;
    }
    return total / 300;
}
var three = new (string Name, Func<double[], double[]> Chart, double Limit)[] {
    ("Shewhart", e => OutlierScores.Ewma<double>(e, 0, 1, 1.0), 3.0), ("EWMA 0.2", e => OutlierScores.Ewma<double>(e, 0, 1, 0.2), 2.86), ("CUSUM", e => OutlierScores.Cusum<double>(e, 0, 1, 0.5), 4.77) };
var shifted = new List<double>();
foreach (var c in three)
{
    double quiet = RunLength(c.Chart, c.Limit, 0, 1), late = RunLength(c.Chart, c.Limit, 0.6, 2);
    shifted.Add(late);
    Console.WriteLine($"{c.Name,-9} run length: {quiet,4:0} with no shift, {late,3:0} with a shift of 0.6 sigma");
}
Check(shifted[1] < shifted[0] / 2 && shifted[2] < shifted[0] / 2, "memory finds small shifts sooner");
```

```text
Shewhart  run length:  394 with no shift, 116 with a shift of 0.6 sigma
EWMA 0.2  run length:  405 with no shift,  24 with a shift of 0.6 sigma
CUSUM     run length:  366 with no shift,  25 with a shift of 0.6 sigma
```

### Answer

On this series EWMA and CUSUM both alarm at pack 167, 17 packs after the change, and the Shewhart chart at 185. One run is luck in part: over hundreds of simulated series with a shift of $0.6\sigma$, the average wait is about 24 packs with EWMA or CUSUM and about 116 with Shewhart, while all three give a false alarm only about once in 370 packs. The Python cell simulates fewer series, so its averages differ a little.

## Limits

The limits assume independent normal values around a known target. With memory in the data the charts alarm far too often: chart the residuals of a model (9.1). Estimating target and spread from a short sample adds its own error.

## Exercises

1. Which chart for a sensor that jumps by $5\sigma$?
2. Why are the EWMA limits narrower at the first samples?

### Solutions

1. The Shewhart chart.
2. $z$ starts at the target and has not yet had time to spread: equation (2).

## Summary

- EWMA remembers with fading weights.
- Compare charts by their run lengths, not by one series.
