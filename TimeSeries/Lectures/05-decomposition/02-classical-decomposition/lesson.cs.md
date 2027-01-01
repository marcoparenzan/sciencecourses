# 5.2 Classical decomposition

**Question.** How is a season estimated once the trend is known?

**You need:** 5.1. **You get:** trend, season and remainder in four steps.

## The idea

The classical recipe, for an additive series:

1. trend $\hat T_t$: centred average with window $m$;
2. detrended values $d_t = y_t - \hat T_t$;
3. season: the mean of $d_t$ for each position in the cycle, then shifted so that the $m$ values sum to zero:
$$\hat S_j = \bar d_j - \frac1m\sum_{i}\bar d_i \tag{1}$$
4. remainder $\hat R_t = y_t - \hat T_t - \hat S_{t \bmod m}$.

Step 3 assumes that the season is **the same every year**. The shift in (1) makes the split unique: without it a constant could move freely between trend and season.

## The picture

The three parts of the **simulated** monthly series.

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

static (T[] Trend, T[] Season, T[] Left) Classical<T>(T[] v, int m) where T : IFloatingPointIeee754<T>
{
    T[] trend = Centred(v, m);
    T[] phase = Enumerable.Range(0, m).Select(j => SeriesStatistics.Mean<T>(
        Enumerable.Range(0, v.Length).Where(t => t % m == j && !T.IsNaN(trend[t])).Select(t => v[t] - trend[t]).ToArray())).ToArray();
    T shift = SeriesStatistics.Mean<T>(phase);
    T[] season = v.Select((_, t) => phase[t % m] - shift).ToArray();
    return (trend, season, v.Select((x, t) => x - trend[t] - season[t]).ToArray());
}
double[] y = Column<double>("season.csv", 1), t = Arange(144);
var (trend, season, rest) = Classical(y, 12);
Panels(t[6..^6], ("trend", trend[6..^6], Blue), ("season", season[6..^6], Green), ("remainder", rest[6..^6], Orange));
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

The estimated season against the one used to build the series.

```ndsharp
double[] built = [-20, -16, -6, 2, 10, 18, 24, 20, 8, -6, -14, -20];
Console.WriteLine("month  built  estimated");
for (int j = 0; j < 12; j++) Console.WriteLine($"{j + 1,5} {built[j],6:0} {season[j],10:0.0}");
Console.WriteLine($"remainder standard deviation: {Math.Sqrt(rest[6..^6].Average(v => v * v)):0.00} (noise used: 3)");
var dec = Classical(Column<Decimal64>("season.csv", 1), 12);
Console.WriteLine($"Decimal64, month 7: {double.CreateChecked(dec.Season[6]):0.0}");
```

```text
month  built  estimated
    1    -20      -20.0
    2    -16      -17.0
    3     -6       -5.3
    4      2        2.2
    5     10       10.8
    6     18       16.7
    7     24       24.4
    8     20       20.6
    9      8        8.8
   10     -6       -8.2
   11    -14      -12.5
   12    -20      -20.5
remainder standard deviation: 2.73 (noise used: 3)
Decimal64, month 7: 24.4
```

## Check

The seasonal values sum to zero, and the parts add back.

```ndsharp
Check(Abs(season[..12].Sum()) < 1e-9, "sums to zero");
Check(Enumerable.Range(6, 132).All(i => Math.Abs(trend[i] + season[i] + rest[i] - y[i]) < 1e-9), "adds back");
Console.WriteLine("checked");
```

```text
checked
```

### Answer

By averaging the detrended values month by month. The estimates are within 2.2 units of the values used to build the series, and the remainder has a standard deviation of 2.73 where the noise had 3.

## Limits

A fixed season, missing ends, no resistance to outliers. STL (5.4) addresses the first and the third.

## Exercises

1. How would you adapt the recipe to a multiplicative series?
2. Why does the trend leak noise?

### Solutions

1. Divide instead of subtract, and make the season average 1; or take logarithms first.
2. It is an average of 12 noisy values: less noisy, not noise free.

## Summary

- Average out the season, average the detrended values by position.
- Classical decomposition assumes a season that never changes.
