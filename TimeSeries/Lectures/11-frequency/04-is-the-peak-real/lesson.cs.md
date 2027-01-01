# 11.4 Is the peak real?

**Question.** The periodogram has a tallest ordinate. Is it a period, or the tallest of many accidents?

**You need:** 11.2, 3.3. **You get:** a test for a hidden period and for white noise.

## The idea

In Gaussian white noise the ordinates are nearly independent, each with an exponential distribution. The tallest of $m$ of them is therefore much taller than the average. **Fisher's g** (1929) measures its share:

$$g = \frac{\max_j I(f_j)}{\sum_j I(f_j)}, \qquad P(g > x) = \sum_{k=1}^{\lfloor 1/x\rfloor} (-1)^{k-1}\binom{m}{k}(1-kx)^{m-1} \tag{1}$$

A small probability says that noise alone would rarely give such a peak.

A second view looks at all frequencies together. The **cumulative periodogram** $C_j = \sum_{i\le j} I(f_i) \big/ \sum_i I(f_i)$ of white noise follows the straight line $2f$, and stays within about $1.36/\sqrt m$ of it 95 times out of 100.

## The picture

The cumulative periodogram of pure noise and of the series with the faint wave.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

var quiet = Spectrum.Periodogram<double>(Column<double>("noise.csv", 1));
var hidden = Spectrum.Periodogram<double>(Column<double>("faint.csv", 1));
NewFigure(9, 4); int panel = 1;
foreach (var (name, p) in new[] { ("noise", quiet), ("faint wave", hidden) })
{
    double band = 1.36 / Math.Sqrt(p.Power.Length);
    Subplot(1, 2, panel++); Plot(p.Frequency, Spectrum.Cumulative<double>(p.Power), Blue, 1.5);
    Plot(p.Frequency, p.Frequency.Map(f => 2 * f + band), Gray, 1, "--"); Plot(p.Frequency, p.Frequency.Map(f => 2 * f - band), Gray, 1, "--");
    Title(name); XLabel("frequency");
}
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

Fisher's test on both series.

```ndsharp
static void Fisher<T>(string name) where T : IFloatingPointIeee754<T>, IMinMaxValue<T>
{
    var p = Spectrum.Periodogram<T>(Column<T>(name + ".csv", 1));
    var (g, probability, frequency) = Spectrum.FisherG(p);
    var cumulative = Spectrum.Cumulative<T>(p.Power);
    double distance = cumulative.Select((c, j) => Math.Abs(double.CreateChecked(c - T.CreateChecked(2) * p.Frequency[j]))).Max();
    Console.WriteLine($"{typeof(T).Name,-9} {name,-6} g = {double.CreateChecked(g):0.000}, probability {double.CreateChecked(probability):0.0000}, period {double.CreateChecked(T.One / frequency):0.00}; cumulative distance {distance:0.000} (band {1.36 / Math.Sqrt(p.Power.Length):0.000})");
}
foreach (var name in new[] { "noise", "faint" }) { Fisher<double>(name); Fisher<Decimal64>(name); }
```

```text
Double    noise  g = 0.023, probability 0.5935, period 23.81; cumulative distance 0.037 (band 0.086)
Decimal64 noise  g = 0.023, probability 0.5935, period 23.81; cumulative distance 0.037 (band 0.086)
Double    faint  g = 0.110, probability 0.0000, period 10.00; cumulative distance 0.099 (band 0.111)
Decimal64 faint  g = 0.110, probability 0.0000, period 10.00; cumulative distance 0.099 (band 0.111)
```

## Check

Simulate white noise many times and count how often $g$ is larger than the value found: the share must agree with the formula.

```ndsharp
var random = new Random(5);
double threshold = Spectrum.FisherG(Spectrum.Periodogram<double>(Column<double>("noise.csv", 1))).G;
double formula = Spectrum.FisherG(Spectrum.Periodogram<double>(Column<double>("noise.csv", 1))).PValue;
int above = 0, trials = 1000;
for (int i = 0; i < trials; i++)
{
    double[] e = Enumerable.Range(0, 500).Select(_ => Simulation.StandardNormal(random)).ToArray();
    if (Spectrum.FisherG(Spectrum.Periodogram<double>(e)).G > threshold) above++;
}
Console.WriteLine($"formula {formula:0.00}, simulation {above / (double)trials:0.00}");
Check(Math.Abs(above / (double)trials - formula) < 0.08, "the simulation agrees");
```

```text
formula 0.59, simulation 0.60
```

### Answer

The test tells them apart. In pure noise the tallest ordinate holds 2.3 % of the total and noise alone would do as much 59 % of the time (a simulation gives 60 %). In the series with the faint wave it holds 11 %, with a probability below 0.0001. The cumulative periodogram is less sharp: its distance, 0.099, stays **inside** the band of 0.111. A test made for one peak sees one peak better.

## Limits

Fisher's test looks for one sharp period in noise that is white. If the series has memory, its spectrum is not flat and broad humps pass for periods: model the memory first (7.7) and test the residuals.

## Exercises

1. Why is a probability computed for the tallest ordinate different from one for an ordinate chosen in advance?
2. An AR(1) with positive $\phi$: where does its cumulative periodogram go?

### Solutions

1. The tallest was chosen after looking: it had $m$ chances to be large.
2. Above the straight line: too much of its power is at low frequencies.

## Summary

- Fisher's g tests the tallest peak.
- The cumulative periodogram tests whiteness at all frequencies.
