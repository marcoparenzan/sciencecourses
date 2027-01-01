# 1.13 Transforms: logarithm and Box-Cox

**Question.** The season grows with the level. Must every method cope with that?

**You need:** 1.3. **You get:** making the swings comparable.

## The idea

Change the scale first. The **logarithm** turns multiplication into addition: $y = T\cdot S\cdot N$ becomes $\ln y = \ln T+\ln S+\ln N$. The family of **Box and Cox** (1964) goes from no change to the logarithm:

$$z = \begin{cases}(y^\lambda - 1)/\lambda & \lambda\ne0\\ \ln y & \lambda = 0\end{cases} \tag{1}$$

Guerrero (1993) chooses $\lambda$ so that the spread within a season is proportional to the level in the same way everywhere.

Forecast $z$, then go back with the inverse. The back-transformed forecast is the **median**, not the mean; intervals transform correctly, end by end.

## The picture

The **simulated** multiplicative series of 1.3 and its logarithm.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] y = Column<double>("monthly.csv", 1), t = Arange(120);
NewFigure(9, 6);
Subplot(2, 1, 1); Plot(t, y, Blue, 1.5); Title("original");
Subplot(2, 1, 2); Plot(t, BoxCox.Transform<double>(y, 0), Orange, 1.5); Title("logarithm"); XLabel("month");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

The spread within each year, first year against last, and the λ of Guerrero.

```ndsharp
static double Sd(double[] v) { var m = v.Average(); return Math.Sqrt(v.Sum(x => (x - m) * (x - m)) / (v.Length - 1)); }
double[] z = BoxCox.Transform<double>(y, 0);
Console.WriteLine($"original: sd of year 1 = {Sd(y[..12]):0.0}, of year 10 = {Sd(y[108..]):0.0}");
Console.WriteLine($"log:      sd of year 1 = {Sd(z[..12]):0.000}, of year 10 = {Sd(z[108..]):0.000}");
Console.WriteLine($"Guerrero lambda: double {BoxCox.GuerreroLambda<double>(y, 12):0.00}, Decimal64 {BoxCox.GuerreroLambda<Decimal64>(Column<Decimal64>("monthly.csv", 1), 12).ToString("0.00", CultureInfo.InvariantCulture)}");
```

```text
original: sd of year 1 = 16.8, of year 10 = 53.7
log:      sd of year 1 = 0.163, of year 10 = 0.175
Guerrero lambda: double -0.04, Decimal64 -0.04
```

## Check

The inverse returns the data.

```ndsharp
double lambda = BoxCox.GuerreroLambda<double>(y, 12);
double[] back = BoxCox.Inverse<double>(BoxCox.Transform<double>(y, lambda), lambda);
Check(back.Zip(y).All(p => Math.Abs(p.First - p.Second) < 1e-6 * p.Second), "round trip");
Console.WriteLine("round trip ok");
```

```text
round trip ok
```

### Answer

No: change the scale. The spread within a year grows from 16.8 to 53.7, while on the logarithm it stays at 0.163 to 0.175. Guerrero\'s method chooses λ = −0.04, practically the logarithm, which is how the data were built.

## Limits

Only for positive data. With zeros, shift or use another model. A transform chosen to make one series look tidy may not suit the next one.

## Exercises

1. Which λ leaves the data unchanged, apart from a shift?
2. Why is the back-transformed mean of $z$ not the mean of $y$?

### Solutions

1. λ = 1.
2. The transform is not linear: the mean of the logarithm is the logarithm of the geometric mean.

## Summary

- Log when swings scale with level.
- Box-Cox, with λ chosen from the data.
