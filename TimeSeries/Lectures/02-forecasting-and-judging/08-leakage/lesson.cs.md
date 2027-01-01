# 2.8 Leakage: using the future by mistake

**Question.** How can a backtest look excellent and the forecast then fail?

**You need:** 2.7. **You get:** three ways a test can lie.

## The idea

**Leakage** is any use, while making or choosing a forecast, of information that would not exist at that moment. It is rarely as crude as reading tomorrow's value. Three usual forms:

1. **A window centred** on the day being forecast (2.7).
2. **Preprocessing fitted on everything**: a mean, a scale, a value to fill gaps, computed on the whole series and then used on its past.
3. **Choosing on the test set**: try many methods, keep the one with the best test score, and report that score. The winner was partly lucky, and luck does not repeat.

The rule: at origin $T$ every number used must be computable from $y_1..y_T$. For choices, keep three stretches in time order: **train** to fit, **validation** to choose, **test** to report, once.

## The picture

A **simulated** rising series. The level "subtracted before modelling" as the past knows it, and as the whole series knows it.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] y = Column<double>("driftwalk.csv", 1), t = Arange(500);
double[] past = t.Map(i => i < 1 ? y[0] : y[..(int)i].Average());
NewFigure(9, 4.2); Plot(t, y, Gray, 0.7, label: "data"); Plot(t, past, Blue, 2, label: "mean of the past");
Plot(t, t.Map(_ => y.Average()), Orange, 2, "--", "mean of everything"); Legend("upper right"); XLabel("t"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

Forecast values 200 to 249 with the two levels.

```ndsharp
double honest = 0, leaked = 0, all = y.Average();
for (int i = 200; i < 250; i++) { honest += Math.Abs(y[i] - y[..i].Average()); leaked += Math.Abs(y[i] - all); }
Console.WriteLine($"mean of the past:     MAE {honest / 50:0.000}");
Console.WriteLine($"mean of everything:   MAE {leaked / 50:0.000}   (knows the values still to come)");
```

```text
mean of the past:     MAE 39.101
mean of everything:   MAE 7.384   (knows the values still to come)
```

Now choosing on the test set. The series is pure noise, so "repeat the value $k$ steps back" is equally useless for every $k$: all have the same true error. We try $k=1\dots60$ on 10 test values and keep the winner.

```ndsharp
static void Choose<T>(T[] y) where T : IFloatingPointIeee754<T>
{
    T Error(int k, int from, int count) =>
        Enumerable.Range(from, count).Aggregate(T.Zero, (s, t) => s + T.Abs(y[t] - y[t - k])) / T.CreateChecked(count);
    int best = Enumerable.Range(1, 60).MinBy(k => Error(k, 100, 10));
    double average = Enumerable.Range(1, 60).Average(k => double.CreateChecked(Error(k, 100, 10)));
    Console.WriteLine($"{typeof(T).Name,-9} winner k = {best}: test MAE {double.CreateChecked(Error(best, 100, 10)):0.000} (average of the 60: {average:0.000}), " +
        $"on 390 new values {double.CreateChecked(Error(best, 110, 390)):0.000}");
}
Choose(Column<double>("noise.csv", 1)); Choose(Column<Decimal64>("noise.csv", 1));
```

```text
Double    winner k = 50: test MAE 0.512 (average of the 60: 0.981), on 390 new values 1.110
Decimal64 winner k = 50: test MAE 0.512 (average of the 60: 0.981), on 390 new values 1.110
```

## Check

The winner must look better on the data that chose it than on new data.

```ndsharp
double[] v = Column<double>("noise.csv", 1);
double Score(int k, int from, int count) => Enumerable.Range(from, count).Average(t => Math.Abs(v[t] - v[t - k]));
int chosen = Enumerable.Range(1, 60).MinBy(k => Score(k, 100, 10));
Check(Score(chosen, 100, 10) < 0.8 * Score(chosen, 110, 390), "optimistic on its own test");
Console.WriteLine("checked");
```

```text
checked
```

### Answer

By using what was not yet known. The level computed on the whole series reads the values still to come: on a rising series its MAE is 7.4, against 39.1 for the level the past allows. Choosing among 60 equally useless rules on 10 test values picks one that shows a MAE of 0.512, when their average is 0.981: on 390 new values the winner costs 1.110.

## Limits

No test proves the absence of leakage. The defence is the design: functions that receive only the past, as the rolling origin of the library does.

## Exercises

1. Missing values filled by linear interpolation: why is that leakage at the edge of the training set?
2. A competition publishes the test period in advance. What can go wrong?

### Solutions

1. Interpolation needs the value **after** the gap, which at the edge of the training set belongs to the test set.
2. Methods are tuned, knowingly or not, to that period. The published scores overstate what will happen later.

## Summary

- Use only what existed at the origin.
- Fit preprocessing on the past.
- Choose on validation, report on a test used once.
