# 5.5 Robust STL and outliers

**Question.** Do three wild months spoil the trend and the season of all the others?

**You need:** 5.4, 1.6. **You get:** a decomposition that outliers do not bend.

## The idea

LOESS minimises squares, so a single wild value pulls the line towards itself, and STL spreads it into the trend and into the same month of other years.

The **robust** version repeats the decomposition, giving each point a weight that falls as its remainder grows:

$$\rho_t = B\!\left(\frac{|R_t|}{6\,\mathrm{median}|R|}\right), \qquad B(u) = (1-u^2)^2 \text{ for } u<1, \text{ else } 0 \tag{1}$$

A point six "typical remainders" away gets weight zero. The outlier then stays where it belongs: in the remainder, clearly visible.

## The picture

The monthly series with three months disturbed (40, 41 and 95).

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

double[] y = Column<double>("spiked.csv", 1), t = Arange(144);
var plain = Stl.Decompose<double>(y, 12, seasonalSpan: 13);
var robust = Stl.Decompose<double>(y, 12, seasonalSpan: 13, innerIterations: 2, robustIterations: 5);
Panels(t, ("data", y, Gray), ("trend: plain", plain.Trend, Orange), ("trend: robust", robust.Trend, Blue), ("remainder: robust", robust.Remainder, Blue));
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
static void Where<T>(int robust) where T : IFloatingPointIeee754<T>
{
    var d = Stl.Decompose<T>(Column<T>("spiked.csv", 1), 12, 13, null, 2, robust);
    double[] r = D(d.Remainder);
    Console.WriteLine($"{typeof(T).Name,-9} robust={robust}: remainder at 40, 41, 95 = {r[40]:0.0}, {r[41]:0.0}, {r[95]:0.0}; elsewhere RMS " +
        $"{Math.Sqrt(r.Where((_, i) => i != 40 && i != 41 && i != 95).Average(v => v * v)):0.00}; weight at 40: {double.CreateChecked(d.RobustnessWeights[40]):0.00}");
}
Where<double>(0); Where<double>(5); Where<Decimal64>(5);
```

```text
Double    robust=0: remainder at 40, 41, 95 = 48.1, 29.2, -45.3; elsewhere RMS 4.15; weight at 40: 1.00
Double    robust=5: remainder at 40, 41, 95 = 65.6, 43.4, -57.2; elsewhere RMS 2.53; weight at 40: 0.00
Decimal64 robust=5: remainder at 40, 41, 95 = 65.6, 43.4, -57.2; elsewhere RMS 2.53; weight at 40: 0.00
```

## Check

The values added were +60, +45 and −55: the robust remainder must recover them within the noise.

```ndsharp
Check(Abs(robust.Remainder[40] - 60) < 10 && Abs(robust.Remainder[41] - 45) < 10 && Abs(robust.Remainder[95] + 55) < 10, "the outliers are in the remainder");
Console.WriteLine("checked");
```

```text
checked
```

### Answer

Plain STL lets them. The three disturbances (+60, +45, −55) appear in the remainder as only 48.1, 29.2 and −45.3, the rest having leaked into trend and season; elsewhere the remainder has RMS 4.15. The robust version recovers 65.6, 43.4 and −57.2 and the others fall to 2.53.

## Limits

A genuine lasting change would be down-weighted as if it were an error. And the method reads the whole series: it finds outliers in the past, it does not raise live alarms.

## Exercises

1. Why the median of $|R|$ and not the standard deviation?
2. Which weight gets a point whose remainder is 3 medians?

### Solutions

1. The standard deviation is itself inflated by the outliers (1.6).
2. $u=0.5$, weight $(1-0.25)^2 = 0.56$.

## Summary

- Down-weight large remainders and repeat.
- Outliers end up where they can be seen.
