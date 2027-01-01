# 5.6 Forecasting the parts

**Question.** Can we forecast each part on its own and add them up?

**You need:** 5.4, 4.4. **You get:** a forecast built from a decomposition.

## The idea

A simple and strong recipe:

1. take logarithms if the season is multiplicative;
2. decompose with STL;
3. forecast the **season** by repeating the last cycle;
4. forecast the **deseasonalised** series $y_t - S_t$ with a method without season: drift or Holt;
5. add, and undo the logarithm.

The remainder is forecast as zero. The decomposition must be computed **from the past only** at each origin, as any other preprocessing (2.8).

## The picture

The **simulated** multiplicative series: two years forecast.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

static void Panels(double[] x, params (string Name, double[] Values, string Color)[] parts)
{
    NewFigure(9, 2.2 * parts.Length);
    for (int i = 0; i < parts.Length; i++) { Subplot(parts.Length, 1, i + 1); Plot(x, parts[i].Values, parts[i].Color, 1); Title(parts[i].Name); }
    ShowFigure();
}
// Centred moving average of period m (a 2×m average when m is even). NaN where the window does not fit.
static T[] Centred<T>(T[] v, int m) where T : IFloatingPointIeee754<T>
{
    int half = m / 2;
    var result = Enumerable.Repeat(T.NaN, v.Length).ToArray();
    for (int t = half; t < v.Length - half; t++)
    {
        T sum = T.Zero;
        for (int i = -half; i <= half; i++) sum += m % 2 == 0 && Math.Abs(i) == half ? v[t + i] / T.CreateChecked(2) : v[t + i];
        result[t] = sum / T.CreateChecked(m);
    }
    return result;
}

static T[] Parts<T>(T[] past, int h) where T : IFloatingPointIeee754<T>
{
    T[] log = past.Select(T.Log).ToArray();
    var d = Stl.Decompose<T>(log, 12, seasonalSpan: 13);
    T[] adjusted = log.Zip(d.Seasonal, (v, s) => v - s).ToArray();
    T[] level = ExponentialSmoothing.Holt<T>(adjusted, T.CreateChecked(0.3), T.CreateChecked(0.05), h).Forecast;
    return level.Select((v, k) => T.Exp(v + d.Seasonal[past.Length - 12 + k % 12])).ToArray();
}
double[] y = Column<double>("monthly.csv", 1), t = Arange(120);
NewFigure(9, 4.5); Plot(t[48..], y[48..], Gray, 1.5, label: "data"); Plot(t[96..], Parts(y[..96], 24), Blue, 2, label: "STL and Holt");
Legend("upper left"); XLabel("month"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

Origins every six months, twelve months ahead.

```ndsharp
static void Contest<T>() where T : IFloatingPointIeee754<T>
{
    T[] v = Column<T>("monthly.csv", 1);
    var stl = RollingOrigin.Evaluate<T>(v, 60, 12, Parts, step: 6);
    var naive = RollingOrigin.Evaluate<T>(v, 60, 12, (p, h) => ReferenceForecasts.SeasonalNaive<T>(p, 12, h), step: 6);
    Console.WriteLine($"{typeof(T).Name,-9} MAE: STL and Holt {stl.Average(f => double.CreateChecked(f.Mae)):0.0}, seasonal naive {naive.Average(f => double.CreateChecked(f.Mae)):0.0}");
}
Contest<double>(); Contest<Decimal64>();
```

```text
Double    MAE: STL and Holt 8.2, seasonal naive 28.4
Decimal64 MAE: STL and Holt 8.2, seasonal naive 28.4
```

## Check

The rolling origin hands the method the past only: its forecast must not change if the future is altered.

```ndsharp
double[] altered = (double[])y.Clone();
for (int i = 96; i < altered.Length; i++) altered[i] = 1;
Check(Parts(altered[..96], 24).SequenceEqual(Parts(y[..96], 24)), "no leakage");
Console.WriteLine("checked");
```

```text
checked
```

### Answer

Yes, and it works well here: STL for the season and Holt for the rest give a MAE of 8.2 over twelve months, against 28.4 for the seasonal naive.

## Limits

The uncertainty of the season and of the trend estimate is ignored. A season that is changing fast is forecast by its last shape.

## Exercises

1. Why forecast the season by its last cycle and not by the average of all?
2. What if step 1 is skipped here?

### Solutions

1. The last cycle follows slow changes; STL has already smoothed it.
2. The additive STL would be applied to a season that grows: part of it ends up in the remainder and the forecast swing is too small at the end.

## Summary

- Decompose, forecast each part, add.
- Redo the decomposition at every origin.
