# 1.6 What is an outlier

**Question.** How far from usual is far, and who decides what is usual?

**You need:** mean, median, 1.2. **You get:** scores, thresholds, and how to measure a detector.

## The idea

An **outlier** is a value that does not fit what could be expected. In time the expectation comes from the **past**, and there are several kinds: a **spike** (one value), a **burst** or level change (many), a change in the **spread**.

A **score** says how unusual $y_t$ is against a window $W_t$ of past values. With mean and standard deviation:

$$z_t = \frac{y_t - \mathrm{mean}(W_t)}{\mathrm{std}(W_t)} \tag{1}$$

The trouble: once an outlier enters the window, it moves the mean and inflates the standard deviation, and **hides** the next one. The median and the **MAD** (median of the distances from the median) barely move, as long as fewer than half the values are bad:

$$z^{rob}_t = \frac{y_t - \mathrm{med}(W_t)}{1.4826\;\mathrm{MAD}(W_t)} \tag{2}$$

The factor makes MAD equal to $\sigma$ for normal data.

A score is not yet an alarm. An alarm needs a threshold, and preferably two (**hysteresis**): it starts above the high one and ends below the low one.

## The picture

500 samples of a **simulated** sensor: two spikes close to each other and a burst of 20 samples.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();

// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] y = Column<double>("sensor.csv", 1), truth = Column<double>("sensor.csv", 2), t = Arange(500);
NewFigure(9, 4.2); Plot(t, y, Gray, 1); XLabel("sample"); YLabel("value"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

Both scores on a window of 60 past samples.

```ndsharp
double[] z = OutlierScores.RollingZScore<double>(y, window: 60);
double[] robust = OutlierScores.RobustZScore<double>(y, window: 60);
NewFigure(9, 4); Plot(t, z, Orange, 1, label: "mean and std"); Plot(t, robust, Blue, 1, label: "median and MAD");
Plot(t, t.Map(_ => 4.0), Gray, 1, "--", "threshold"); XLabel("sample"); YLabel("score"); Legend("upper left"); ShowFigure();
foreach (int i in new[] { 150, 152, 300, 310, 319 })
    Console.WriteLine($"sample {i}: z = {z[i],5:0.0}   robust = {robust[i],5:0.0}");
```

![Figure 2](lesson.cs_images/cell-006-1.png)

```text
sample 150: z =   9.9   robust =   9.9
sample 152: z =   5.6   robust =   9.2
sample 300: z =   4.0   robust =   4.2
sample 310: z =   2.5   robust =   3.9
sample 319: z =   1.7   robust =   2.4
```

From scores to alarms: enter above 4, leave below 2. Then count, sample by sample, what was caught.

$$\text{precision} = \frac{\text{alarmed and truly odd}}{\text{alarmed}}, \qquad \text{recall} = \frac{\text{alarmed and truly odd}}{\text{truly odd}} \tag{3}$$

```ndsharp
static void Judge<T>(string name, T[] score, double[] truth) where T : IFloatingPointIeee754<T>
{
    var trigger = new HysteresisTrigger<T>(enter: T.CreateChecked(4), exit: T.CreateChecked(2));
    var alarm = new bool[score.Length];
    for (int i = 0; i < score.Length; i++) { trigger.Push(score[i]); alarm[i] = trigger.Active; }
    int hit = Enumerable.Range(0, score.Length).Count(i => alarm[i] && truth[i] == 1);
    Console.WriteLine(string.Create(CultureInfo.InvariantCulture,
        $"{name,-15} {typeof(T).Name,-9} alarmed {alarm.Count(v => v),3}  precision {(double)hit / alarm.Count(v => v):0.00}  recall {hit / truth.Sum():0.00}"));
}
Judge("mean and std", z, truth);
Judge("median and MAD", robust, truth);
Judge("median and MAD", OutlierScores.RobustZScore<Decimal64>(Column<Decimal64>("sensor.csv", 1), window: 60), truth);
```

```text
mean and std    Double    alarmed  10  precision 1.00  recall 0.45
median and MAD  Double    alarmed  20  precision 1.00  recall 0.91
median and MAD  Decimal64 alarmed  20  precision 1.00  recall 0.91
```

## Check

Equation (2) by hand at one sample.

```ndsharp
double[] past = y[240..300];
double median = SeriesStatistics.Quantile<double>(past, 0.5);
double mad = SeriesStatistics.Quantile<double>(past.Map(v => Math.Abs(v - median)), 0.5);
double byHand = (y[300] - median) / (1.4826 * mad);
Console.WriteLine($"by hand {byHand:0.000}, library {robust[300]:0.000}");
Check(Abs(byHand - robust[300]) < 1e-3, "same score");
```

```text
by hand 4.200, library 4.200
```

### Answer

The window and the score decide. Both see the first spike. The second, two samples later, falls from 9.2 with median and MAD to 5.6 with mean and standard deviation, which the first spike has inflated. In the burst the difference is larger: recall 0.45 against 0.91, both with precision 1. The first samples of a long burst are easy; as the burst fills the window it starts to look usual, for both scores.

## Limits

Both scores assume that the usual level is constant inside the window. With a season or a trend, score what is left after removing them (part 9). And an unusual value is not always a wrong one.

## Exercises

1. Raise the entry threshold to 6. Which moves more, precision or recall?
2. Why must the window hold **past** values only?

### Solutions

1. Fewer alarms: recall can only fall or stay; precision usually rises. Try it by changing `enter`.
2. An alarm is wanted when the value arrives. A window that reads the future also gives a better score in the test than the detector will ever reach in use (lesson 2.8).

## Summary

- Usual comes from the past; median and MAD resist what they are looking for.
- Score, then thresholds with hysteresis, then precision and recall against known cases.
