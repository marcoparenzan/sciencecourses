# 1.9 From a question to a KPI: why we analyse a series

**Question.** We have the data and the methods. Where do we start?

**You need:** 1.2. **You get:** the order in which to think about a problem.

## The idea

Not from either. Start from **why**, then **what**, then **how** (the "golden circle" of S. Sinek), a habit used in [SignalLab](https://github.com/marcoparenzan/SignalLab):

| | Question | Example |
|---|---|---|
| **Why** | Which decision, which indicator? | Keep the line producing: lower downtime. |
| **What** | Which analysis answers it? | Detect faults early; forecast the load. |
| **How** | Which method and tool? | CUSUM, hysteresis, in C# or Python. |

An indicator (KPI) is a number with a definition, a unit, a period and a target, computed from data. If no decision changes with its value, it is not one.

$$\text{availability} = \frac{\text{planned time} - \text{downtime}}{\text{planned time}} \tag{1}$$

A method chosen before the question tends to answer a different one.

## The picture

One hour of a **simulated** production line: running or stopped.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] running = Column<double>("line.csv", 4), t = Arange(3600);
NewFigure(9, 4.2); Plot(t, running, Blue, 1.5); YLim(-0.1, 1.2); XLabel("second"); Title("1 = running"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

The indicator, with its definition in the code.

```ndsharp
static void Availability<T>() where T : IFloatingPointIeee754<T>
{
    T[] running = Column<T>("line.csv", 4);
    T planned = T.CreateChecked(running.Length), up = T.Zero;
    foreach (var v in running) up += v;
    T value = up / planned;
    Console.WriteLine($"{typeof(T).Name,-9} planned {planned} s, downtime {planned - up} s, availability {double.CreateChecked(value):P2}, target 95 %: {(value >= T.Parse("0.95", CultureInfo.InvariantCulture) ? "met" : "missed")}");
}
Availability<double>(); Availability<Decimal64>();
```

```text
Double    planned 3600 s, downtime 300 s, availability 91.67 %, target 95 %: missed
Decimal64 planned 3600 s, downtime 300.0000 s, availability 91.67 %, target 95 %: missed
```

## Check

The same number, counted as stops.

```ndsharp
int stops = Enumerable.Range(1, 3599).Count(i => running[i] == 0 && running[i - 1] == 1);
double down = running.Count(v => v == 0);
Console.WriteLine($"{stops} stops, {down / stops:0} s each on average");
Check(Abs(1 - down / 3600 - running.Average()) < 1e-12, "same indicator");
```

```text
2 stops, 150 s each on average
```

### Answer

With why: the decision and its indicator. For the line the availability is 91.67 % against a target of 95 %: two stops of 150 seconds on average. Only then is it worth asking which analysis would shorten them.

## Limits

Indicators can be met by gaming them: a planned stop that is not counted improves availability without improving anything. One number never tells the whole story (9.10).

## Exercises

1. Write why, what and how for the energy bill of a building.
2. What is missing from "reduce anomalies by 10 %"?

### Solutions

1. Why: pay less; what: forecast the daily consumption and find the waste; how: a model with temperature and calendar, and a seasonal score.
2. A definition of anomaly, a period, a starting value, and what it is for.

## Summary

- Why, what, how: in this order.
- A KPI has definition, unit, period, target.
