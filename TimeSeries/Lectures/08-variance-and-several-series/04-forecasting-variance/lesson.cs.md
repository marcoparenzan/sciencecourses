# 8.4 Forecasting the variance

**Question.** How uncertain is tomorrow, and how uncertain is a day three weeks ahead?

**You need:** 8.3. **You get:** intervals that widen and narrow with the times.

## The idea

One step ahead the variance is known exactly from (1) of 8.3. Further ahead

$$\sigma^2_{T+h} = \bar\sigma^2 + (\alpha+\beta)^{h-1}\left(\sigma^2_{T+1}-\bar\sigma^2\right) \tag{1}$$

it returns **geometrically** to the long run value $\bar\sigma^2$. The half life of a shock is $\ln 0.5/\ln(\alpha+\beta)$ steps.

So the interval for tomorrow, $\pm1.96\,\sigma_{T+1}$, is narrow in calm times and wide in agitated ones, while far ahead all forecasts agree.

## The picture

Forecasts of $\sigma$ from the calmest and from the wildest day.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

static void Correlogram(int rows, int cols, int index, double[] values, int n, string title)
{
    var k = Arange(values.Length - 1).Map(i => i + 1);
    var band = 1.96 / Math.Sqrt(n);
    Subplot(rows, cols, index); Bar(k, values[1..], color: Blue, width: 0.5); Plot(k, k.Map(_ => band), Gray, 1, "--"); Plot(k, k.Map(_ => -band), Gray, 1, "--"); Title(title);
}

double[] y = Column<double>("returns.csv", 1);
var model = Garch11.FitVarianceTargeting<double>(y);
double[] v = model.ConditionalVariances(y);
int calm = Array.IndexOf(v, v.Min()), wild = Array.IndexOf(v, v.Max());
double[] h = Arange(60).Map(i => i + 1);
double[] a = model.ForecastVariance(y[..calm], 60).Map(x => Math.Sqrt(x)), b = model.ForecastVariance(y[..wild], 60).Map(x => Math.Sqrt(x));
NewFigure(9, 4.2); Plot(h, a, Blue, 2, label: "from a calm day"); Plot(h, b, Orange, 2, label: "from a wild day");
Plot(h, h.Map(_ => Math.Sqrt(model.UnconditionalVariance)), Gray, 1, "--", "long run"); Legend("upper right"); XLabel("days ahead"); YLabel("sigma"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
Console.WriteLine($"sigma one day ahead: calm {a[0]:0.00}, wild {b[0]:0.00}; 60 days ahead {a[^1]:0.00} and {b[^1]:0.00}");
Console.WriteLine($"half life {Math.Log(0.5) / Math.Log(model.Persistence):0.0} days");
```

```text
sigma one day ahead: calm 0.70, wild 1.55; 60 days ahead 0.94 and 0.95
half life 8.4 days
```

## Check

How often does the next change fall outside $\pm1.96\,\sigma$? With a fixed width and with GARCH, in the calmest and wildest fifth of the days.

```ndsharp
double fixedSd = Math.Sqrt(y.Average(x => x * x));
int[] order = Enumerable.Range(0, y.Length).OrderBy(i => v[i]).ToArray();
double Outside(IEnumerable<int> days, Func<int, double> sd) => days.Average(i => Math.Abs(y[i]) > 1.96 * sd(i) ? 1.0 : 0.0);
var quiet = order.Take(300).ToArray(); var loud = order.TakeLast(300).ToArray();
Console.WriteLine($"fixed width: calm days {Outside(quiet, _ => fixedSd):P1}, wild days {Outside(loud, _ => fixedSd):P1}");
Console.WriteLine($"GARCH width: calm days {Outside(quiet, i => Math.Sqrt(v[i])):P1}, wild days {Outside(loud, i => Math.Sqrt(v[i])):P1}");
Check(Outside(loud, i => Math.Sqrt(v[i])) < Outside(loud, _ => fixedSd), "GARCH covers wild days better");
```

```text
fixed width: calm days 2.0 %, wild days 11.7 %
GARCH width: calm days 4.7 %, wild days 5.0 %
```

### Answer

Tomorrow the standard deviation is 0.70 from the calmest day and 1.55 from the wildest; sixty days ahead both are about 0.95 (half life 8.4 days). A fixed width is missed on 2.0 % of calm days and 11.7 % of wild ones; the GARCH width on 4.7 % and 5.0 %, close to the intended 5 % in both.

## Limits

The parameters were estimated on the whole series, so this check flatters the model; a fair test refits in a rolling origin (2.7). The variance forecast says nothing about the direction.

## Exercises

1. With persistence 0.95, what is the half life?
2. Why is the fixed width wrong in two opposite ways?

### Solutions

1. $\ln 0.5/\ln 0.95\approx13.5$ steps.
2. It is an average: too wide when calm, too narrow when wild.

## Summary

- Variance forecasts decay to the long run.
- Intervals follow the times.
