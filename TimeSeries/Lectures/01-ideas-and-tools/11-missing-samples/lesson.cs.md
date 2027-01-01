# 1.11 Missing samples

**Question.** Some months are empty. What should go there?

**You need:** 1.10. **You get:** ways to fill a gap, and their cost.

## The idea

First ask **why** they are missing: at random (a lost message) or because of the value itself (a sensor that fails when hot). Then choose:

| Method | Fills with | Good for |
|---|---|---|
| leave as missing | nothing | methods that accept it (6.6) |
| carry forward | the last value | states, settings |
| linear interpolation | a straight line | short gaps in smooth series |
| seasonal | same month of nearby years | gaps in seasonal series |

Every filled value is **invented**: mark it, and never count it as evidence. Interpolation reads the future, so it must not be used in a backtest (2.8).

## The picture

Hide five consecutive months of a **simulated** seasonal series and fill them three ways.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] full = Column<double>("season.csv", 1), t = Arange(144);
int first = 65, last = 69;
double[] Fill(Func<int, double> value) { var y = (double[])full.Clone(); for (int i = first; i <= last; i++) y[i] = value(i); return y; }
double[] carried = Fill(_ => full[first - 1]);
double[] linear = Fill(i => full[first - 1] + (full[last + 1] - full[first - 1]) * (i - first + 1) / (last - first + 2));
double[] seasonal = Fill(i => (full[i - 12] + full[i + 12]) / 2);
NewFigure(9, 4.5); Plot(t[55..80], full[55..80], Black, 2, label: "true"); Plot(t[55..80], carried[55..80], Gray, 1.5, label: "carried forward");
Plot(t[55..80], linear[55..80], Orange, 1.5, label: "linear"); Plot(t[55..80], seasonal[55..80], Blue, 1.5, label: "seasonal"); Legend("upper left"); XLabel("month"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
foreach (var (name, y) in new[] { ("carried forward", carried), ("linear", linear), ("seasonal", seasonal) })
    Console.WriteLine($"{name,-16} mean absolute error in the gap {Accuracy.Mae<double>(full[first..(last + 1)], y[first..(last + 1)]):0.0}");
```

```text
carried forward  mean absolute error in the gap 10.7
linear           mean absolute error in the gap 12.5
seasonal         mean absolute error in the gap 3.6
```

## Check

The danger of filling: how much smoother does linear interpolation make the series look?

```ndsharp
double Roughness(double[] y) => Enumerable.Range(first, last - first + 1).Average(i => Math.Abs(y[i] - y[i - 1]));
Console.WriteLine($"mean step inside the gap: true {Roughness(full):0.0}, interpolated {Roughness(linear):0.0}, carried {Roughness(carried):0.0}");
Check(Roughness(linear) < Roughness(full), "interpolation hides variability");
```

```text
mean step inside the gap: true 8.9, interpolated 4.6, carried 0.0
```

### Answer

It depends on the series. With a strong season, carrying forward errs by 10.7, a straight line by 12.5 and the same months of the nearby years by 3.6. Interpolated values also move half as much as real ones (4.6 against 8.9 per step): filled data look calmer than life.

## Limits

One gap is an illustration, not a study. Long gaps cannot be filled credibly by any method: say so, and split the series.

## Exercises

1. Why is zero usually the worst filler?
2. Give a case where the missingness carries information.

### Solutions

1. Zero is a legal value that looks like an event.
2. A meter that stops reporting during a power cut.

## Summary

- Ask why it is missing.
- Filled values are guesses: mark them.
