# 4.4 Holt: a level and a slope

**Question.** How do we follow a series that climbs, and notices when it stops climbing?

**You need:** 4.2. **You get:** smoothing for trends.

## The idea

Holt (1957) keeps two numbers, a level and a **slope**, and smooths both:

$$\hat y_{t|t-1} = \ell_{t-1}+b_{t-1} \tag{1}$$
$$\ell_t = \hat y_{t|t-1} + \alpha\,(y_t - \hat y_{t|t-1}) \tag{2}$$
$$b_t = \beta\,(\ell_t-\ell_{t-1}) + (1-\beta)\, b_{t-1} \tag{3}$$

The forecast is a straight line: $\hat y_{T+h} = \ell_T + h\,b_T$.

$\alpha$ says how fast the level follows the data, $\beta$ how fast the slope follows the level. A small $\beta$ gives a steady slope that turns late; a large one turns early and shakes.

## The picture

A **simulated** series whose slope changes twice, with forecasts of 30 steps from three points.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] y = Column<double>("trend.csv", 1), t = Arange(200);
NewFigure(9, 4.5); Plot(t, y, Gray, 1, label: "data");
foreach (int T in new[] { 60, 110, 170 })
{
    Plot(t[T..(T + 30)], ExponentialSmoothing.Holt<double>(y[..T], 0.3, 0.1, 30).Forecast, Blue, 2);
    Plot(t[T..(T + 30)], ExponentialSmoothing.Ses<double>(y[..T], 0.3, 30).Forecast, Orange, 2);
}
Legend("upper left"); XLabel("t (blue: Holt, orange: simple smoothing)"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
static void Compare<T>() where T : IFloatingPointIeee754<T>
{
    T[] v = Column<T>("trend.csv", 1);
    T a = T.CreateChecked(0.3), b = T.CreateChecked(0.1);
    var holt = RollingOrigin.Evaluate<T>(v, 40, 10, (p, h) => ExponentialSmoothing.Holt<T>(p, a, b, h).Forecast, step: 5);
    var ses = RollingOrigin.Evaluate<T>(v, 40, 10, (p, h) => ExponentialSmoothing.Ses<T>(p, a, h).Forecast, step: 5);
    Console.WriteLine($"{typeof(T).Name,-9} MAE over 10 steps: Holt {holt.Average(f => double.CreateChecked(f.Mae)):0.00}, simple smoothing {ses.Average(f => double.CreateChecked(f.Mae)):0.00}");
}
Compare<double>(); Compare<float>(); Compare<Decimal64>();
var last = ExponentialSmoothing.Holt<double>(y, 0.3, 0.1, 1);
Console.WriteLine($"final level {last.Level:0.00}, slope {last.Trend:0.000}");
```

```text
Double    MAE over 10 steps: Holt 2.74, simple smoothing 3.92
Single    MAE over 10 steps: Holt 2.74, simple smoothing 3.92
Decimal64 MAE over 10 steps: Holt 2.74, simple smoothing 3.92
final level 173.31, slope 0.550
```

## Check

On an exact straight line Holt must make no error at all.

```ndsharp
double[] line = Arange(50).Map(i => 3 + 2 * i);
var exact = ExponentialSmoothing.Holt<double>(line, 0.4, 0.2, 5);
Check(exact.Sse < 1e-18 && Math.Abs(exact.Forecast[4] - (3 + 2 * 54)) < 1e-9, "a line is reproduced");
Console.WriteLine($"five steps ahead: {exact.Forecast[4]}");
```

```text
five steps ahead: 111
```

### Answer

With two smoothed numbers, level and slope. Over 10 steps Holt has a MAE of 2.74 where simple smoothing has 3.92: a flat forecast falls behind a trend.

## Limits

The line goes on for ever, whatever the horizon (4.5). Just after a change of slope the method overshoots.

## Exercises

1. What is Holt with $\beta=0$?
2. Which parameter would you raise to react faster at a turning point, and at what price?

### Solutions

1. The slope stays at its first value for ever.
2. $\beta$; the slope then also follows noise.

## Summary

- Two states: level and slope.
- The forecast is a line from the current level.
