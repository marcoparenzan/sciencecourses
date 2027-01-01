# 3.6 The random walk and its traps

**Question.** Two series rise. One returns to its line after a shock, the other does not. Which is which?

**You need:** 1.4, 3.4. **You get:** drift against trend, and why the difference matters.

## The idea

Two ways to go up:

$$\text{trend plus noise: } y_t = a + d\,t + e_t \qquad \text{walk with drift: } y_t = y_{t-1} + d + e_t \tag{1}$$

The second can be written $y_t = y_0 + d\,t + \sum_{s\le t} e_s$: the same line, plus the **sum** of all past shocks.

In the first, a shock is forgotten at once, and far forecasts keep a constant uncertainty. In the second, a shock stays for ever, and uncertainty grows as $\sqrt h$. The pictures can look alike; the consequences do not.

To remove the trend: **subtract a fitted line** in the first case, **difference** in the second. Using the wrong remedy leaves a residual with its own artificial memory.

## The picture

A **simulated** walk with drift, and a line with noise built to rise at the same rate.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] walk = Column<double>("driftwalk.csv", 1), e = Column<double>("walk.csv", 1);
double[] t = Arange(500);
double[] shocks = SeriesStatistics.Difference<double>(e, 1);
double[] line = t.Map(i => 50 + 0.3 * i + 3 * shocks[(int)i % shocks.Length]);
NewFigure(9, 4.5); Plot(t, walk, Blue, 1, label: "walk with drift"); Plot(t, line, Orange, 1, label: "trend plus noise"); Legend("upper left"); XLabel("t"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

Remove a fitted line from each, and differencing from each. Then look at $r_1$.

```ndsharp
static double[] Detrend(double[] v)
{
    double n = v.Length, mx = (n - 1) / 2, my = v.Average();
    double slope = v.Select((y, i) => (i - mx) * (y - my)).Sum() / v.Select((_, i) => (i - mx) * (i - mx)).Sum();
    return v.Select((y, i) => y - my - slope * (i - mx)).ToArray();
}
foreach (var (name, v) in new[] { ("walk", walk), ("line", line) })
{
    Console.WriteLine($"{name}: line removed r1 = {SeriesStatistics.Acf<double>(Detrend(v), 1)[1],6:0.000}   " +
        $"differenced r1 = {SeriesStatistics.Acf<double>(SeriesStatistics.Difference<double>(v, 1), 1)[1],6:0.000}");
}
```

```text
walk: line removed r1 =  0.993   differenced r1 =  0.066
line: line removed r1 =  0.000   differenced r1 = -0.469
```

## Check

The right remedy leaves nothing: $r_1$ near zero.

```ndsharp
Check(Abs(SeriesStatistics.Acf<double>(SeriesStatistics.Difference<double>(walk, 1), 1)[1]) < 0.1, "walk: difference");
Check(Abs(SeriesStatistics.Acf<double>(Detrend(line), 1)[1]) < 0.1, "line: detrend");
Console.WriteLine("checked");
```

```text
checked
```

### Answer

The one with trend plus noise returns; the walk does not. Removing a line from the walk leaves $r_1 = 0.993$, the shocks still piled up, while differencing leaves 0.066. For the line it is the opposite: removing it leaves 0.000, differencing creates $-0.469$.

## Limits

With a short series the two cannot be told apart reliably. What is known about the process often decides better than a test.

## Exercises

1. A shock of +10 at time 100: how much of it remains at time 200 in each model?
2. Which model does the drift method (2.2) match?

### Solutions

1. Trend plus noise: nothing. Walk: all of it.
2. The walk with drift.

## Summary

- A trend forgets shocks; a walk keeps them.
- Detrend the first, difference the second.
