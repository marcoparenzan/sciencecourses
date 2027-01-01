# 8.1 Variance that changes

**Question.** The values cannot be predicted at all. Is there really nothing to forecast?

**You need:** 3.5, 1.5. **You get:** how to see volatility clustering.

## The idea

Some series have no memory in their **values** and a strong memory in their **size**: calm periods and agitated periods follow one another. Daily price changes are the classic case; vibration, network traffic and wind can behave the same way.

Formally $E[y_t\mid\text{past}] = 0$ but

$$\sigma_t^2 = \mathrm{Var}(y_t \mid \text{past}) \tag{1}$$

changes with $t$. The signature: the ACF of $y_t$ is flat, the ACF of $y_t^2$ is not. White noise means uncorrelated, **not independent**.

A point forecast is useless here. A forecast of the **spread** is not: it says how large the risk is tomorrow.

## The picture

**Simulated** daily changes in percent, and the correlations of the values and of their squares.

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
double[] square = y.Map(v => v * v);
NewFigure(9, 8);
Subplot(3, 1, 1); Plot(Arange(1500), y, Blue, 0.7); Title("daily change, %");
Correlogram(3, 1, 2, SeriesStatistics.Acf<double>(y, 20), y.Length, "ACF of the values");
Correlogram(3, 1, 3, SeriesStatistics.Acf<double>(square, 20), y.Length, "ACF of the squares");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

Ljung-Box on both, and the standard deviation in windows of 100 days.

```ndsharp
static void Test<T>() where T : IFloatingPointIeee754<T>
{
    T[] y = Column<T>("returns.csv", 1);
    T[] square = y.Select(v => v * v).ToArray();
    Console.WriteLine($"{typeof(T).Name,-9} values: p = {double.CreateChecked(SeriesStatistics.LjungBox<T>(y, 20).PValue):0.000}   squares: p = {double.CreateChecked(SeriesStatistics.LjungBox<T>(square, 20).PValue):0.0e0}");
}
Test<double>(); Test<Decimal64>();
double[] sd = Arange(15).Map(i => Math.Sqrt(y[((int)i * 100)..((int)i * 100 + 100)].Average(v => v * v)));
Console.WriteLine($"standard deviation by 100 days: smallest {sd.Min():0.00}, largest {sd.Max():0.00}");
```

```text
Double    values: p = 0.313   squares: p = 2.5e-13
Decimal64 values: p = 0.313   squares: p = 2.5e-13
standard deviation by 100 days: smallest 0.76, largest 1.22
```

## Check

Shuffle the days: the distribution is the same, the clustering is gone.

```ndsharp
var random = new Random(3);
double[] shuffled = y.OrderBy(_ => random.Next()).ToArray();
double before = SeriesStatistics.Acf<double>(square, 1)[1], after = SeriesStatistics.Acf<double>(shuffled.Map(v => v * v), 1)[1];
Console.WriteLine($"lag-1 correlation of squares: {before:0.000} in order, {after:0.000} shuffled");
Check(before > 0.08 && Abs(after) < 0.08, "order matters");
```

```text
lag-1 correlation of squares: 0.096 in order, -0.041 shuffled
```

### Answer

The size can be forecast. The values pass Ljung-Box ($p=0.31$), their squares fail it completely ($p\approx10^{-13}$), and the standard deviation in blocks of 100 days ranges from 0.76 to 1.22. Shuffling the days removes the correlation of the squares.

## Limits

A single jump in level also produces autocorrelated squares. Look at the plot and remove trends and seasons from the mean first.

## Exercises

1. Are uncorrelated values necessarily independent?
2. Why look at squares and not at the values?

### Solutions

1. No: these squares are correlated although the values are not.
2. The sign is unpredictable and cancels; the square keeps the size.

## Summary

- Volatility clusters.
- Flat ACF of values, visible ACF of squares.
