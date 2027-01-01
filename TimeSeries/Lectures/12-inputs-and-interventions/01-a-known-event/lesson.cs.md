# 12.1 A known event: step, pulse, fade

**Question.** The price changed on day 120 and an advertisement ran on day 200. How is that written in a model?

**You need:** 1.6, 7.4. **You get:** three regressors that describe events.

## The idea

Part 9 looked for surprises nobody announced. Here the date is **known**, and the question is the size and shape of the effect. This is **intervention analysis** (Box and Tiao, 1975):

$$y_t = \mu + \omega\, x_t + N_t \tag{1}$$

$N_t$ is the series as it would be without the event, an ARMA; $x_t$ describes the event:

| Shape | $x_t$ | Meaning |
|---|---|---|
| **Step** | 0 before $T$, 1 from $T$ on | a permanent change |
| **Pulse** | 1 at $T$ only | one disturbed sample |
| **Fade** | $\delta^{\,t-T}$ from $T$ on, $0<\delta<1$ | a jump that dies out |

A step with its effect built up gradually is $\omega/(1-\delta B)$ applied to a step: it approaches $\omega/(1-\delta)$. Choose the shape **from knowledge of the event**, before looking at the numbers.

## The picture

**Simulated** daily orders and the three shapes.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] y = Column<double>("campaign.csv", 1);
int n = y.Length;
NewFigure(9, 7);
Subplot(2, 1, 1); Plot(Arange(n), y, Gray, 1); Title("orders per day");
Subplot(2, 1, 2); Plot(Arange(n), Interventions.Step<double>(n, 120), Blue, 1.5); Plot(Arange(n), Interventions.Decay<double>(n, 200, 0.7), Orange, 1.5); Title("step at 120 and fade from 200"); XLabel("day");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

The tempting method: the average after minus the average before. It changes with the window chosen.

```ndsharp
static void BeforeAfter<T>() where T : IFloatingPointIeee754<T>
{
    T[] y = Column<T>("campaign.csv", 1);
    foreach (var window in new[] { 5, 20, 80 })
    {
        T change = SeriesStatistics.Mean<T>(y.AsSpan(120, window)) - SeriesStatistics.Mean<T>(y.AsSpan(120 - window, window));
        Console.WriteLine($"{typeof(T).Name,-9} {window,3} days each side: {double.CreateChecked(change):0.0}");
    }
}
BeforeAfter<double>(); BeforeAfter<Decimal64>();
```

```text
Double      5 days each side: 10.6
Double     20 days each side: 9.8
Double     80 days each side: 9.7
Decimal64   5 days each side: 10.6
Decimal64  20 days each side: 9.8
Decimal64  80 days each side: 9.7
```

## Check

How much can two averages differ when **nothing** happened? Compare windows of the same sizes inside the first 120 days.

```ndsharp
foreach (var window in new[] { 5, 20 })
{
    var changes = Enumerable.Range(window, 120 - 2 * window).Select(t => SeriesStatistics.Mean<double>(y.AsSpan(t, window)) - SeriesStatistics.Mean<double>(y.AsSpan(t - window, window))).ToArray();
    double spread = Math.Sqrt(changes.Average(c => c * c));
    Console.WriteLine($"{window,3} days, no event: typical difference {spread:0.0}");
    Check(spread > 0.5, "averages move by themselves");
}
```

```text
  5 days, no event: typical difference 3.4
 20 days, no event: typical difference 1.6
```

### Answer

The new price is a **step** from day 120, the advertisement a **fade** from day 200. The tempting comparison of averages says 10.6, 9.8 or 9.7 for the price depending on the window, while averages of 5 days move by about 3.4 when nothing happens at all (1.6 with 20 days). It gives a number and no idea of how far to trust it.

## Limits

Before and after says nothing about cause: something else may have changed on the same day. Events chosen because the series moved ("what happened around the jump?") give effects that are too large.

## Exercises

1. A shop was closed for one week. Which $x_t$?
2. What is the long-run effect of $\omega = 10$, $\delta = 0.8$ applied to a step?

### Solutions

1. A pulse on the weekly value, or a step that goes up at the reopening, on daily data.
2. $10 / (1 - 0.8) = 50$.

## Summary

- Step, pulse and fade describe known events.
- Two averages ignore the memory of the series.
