# 10.4 Bootstrap of the residuals

**Question.** The errors are lopsided: large positive surprises, small negative ones. What interval then?

**You need:** 10.3, 7.7. **You get:** intervals without assuming a shape.

## The idea

Let the data supply the distribution. Draw shocks **with replacement** from the residuals of the model, push them through the model to make one possible future, repeat a few thousand times:

$$y^*_{T+h} = f(y^*_{T+h-1},\dots) + e^*_h, \qquad e^*_h \text{ drawn from } \{\hat e_1,\dots,\hat e_n\} \tag{1}$$

The interval at horizon $h$ is between the quantiles of the simulated values. It can be **asymmetric**, and it works for models whose $\sigma_h$ has no formula.

It still assumes the shocks are independent and identically distributed.

## The picture

**Simulated**: an AR(1) whose shocks are exponential, shifted to mean zero.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] y = Column<double>("skewed.csv", 1);
var model = ArimaModel.FitHannanRissanen<double>(y, 1, 0, 0);
double[] e = model.Residuals(y)[1..];
double[] centres = Arange(24).Map(i => -3 + i * 0.5);
NewFigure(9, 4.2); Bar(centres, centres.Map(c => e.Count(v => v >= c - 0.25 && v < c + 0.25) / (e.Length * 0.5)), color: Blue, width: 0.45); XLabel("residual"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

90 % intervals one step ahead and ten steps ahead, by bootstrap and by the normal formula.

```ndsharp
double last = y[^1];
double[] Path(double[] shocks)
{
    double value = last;
    return shocks.Select(s => value = model.Constant + model.Phi[0] * value + s).ToArray();
}
var boot = Intervals.Bootstrap<double>(e, Path, 10, 5000, 0.9, new Random(1));
var normal = Intervals.Normal<double>(model.Forecast(y, 10), Intervals.ArimaStandardErrors(model, 10), 0.9);
double[] point = model.Forecast(y, 10);
foreach (int h in new[] { 0, 9 })
    Console.WriteLine($"h = {h + 1,2}: forecast {point[h]:0.00}   bootstrap [{boot.Lower[h]:0.00}, {boot.Upper[h]:0.00}]   normal [{normal.Lower[h]:0.00}, {normal.Upper[h]:0.00}]");
```

```text
h =  1: forecast 10.23   bootstrap [8.76, 13.22]   normal [7.91, 12.55]
h = 10: forecast 10.13   bootstrap [7.84, 13.46]   normal [7.26, 13.00]
```

## Check

Over the series: how often does the next value fall below the lower limit and above the upper one? Each side should be 5 %.

```ndsharp
double[] fitted = Enumerable.Range(1, y.Length - 1).Select(t => model.Constant + model.Phi[0] * y[t - 1]).ToArray();
double low = SeriesStatistics.Quantile<double>(e, 0.05), high = SeriesStatistics.Quantile<double>(e, 0.95), z = 1.645 * Math.Sqrt(model.InnovationVariance);
double Share(Func<double, bool> test) => e.Count(test) / (double)e.Length;
Console.WriteLine($"residual quantiles: below {Share(v => v < low):P1}, above {Share(v => v > high):P1}");
Console.WriteLine($"normal formula:     below {Share(v => v < -z):P1}, above {Share(v => v > z):P1}");
Check(Share(v => v < -z) < 0.01, "the normal lower limit is never reached");
```

```text
residual quantiles: below 5.0 %, above 5.0 %
normal formula:     below 0.0 %, above 8.7 %
```

### Answer

A bootstrap one. One step ahead it gives [8.76, 13.22] around 10.23, longer above than below; the normal formula gives [7.91, 12.55]. On the residuals, the normal lower limit is **never** crossed and the upper one 8.7 % of the time, instead of 5 % on each side.

## Limits

Shocks with clustering (8.1) must not be drawn independently. Parameter uncertainty is ignored. The extreme quantiles cannot exceed what is in the residuals.

## Exercises

1. Why must the residuals be centred?
2. How would you get a 99.9 % limit?

### Solutions

1. Otherwise their mean acts as a drift.
2. You cannot from 800 residuals alone: a model of the tail would be needed.

## Summary

- Resample residuals, simulate futures.
- Asymmetric intervals for free.
