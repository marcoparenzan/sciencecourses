# 6.6 Missing data

**Question.** The sensor was silent for thirty samples. What do we know in the meantime?

**You need:** 6.3. **You get:** filtering through gaps.

## The idea

The filter handles a missing $y_t$ with no trick: **predict, and do not update**.

$$x \leftarrow Fx, \qquad P \leftarrow FPF^\top + Q \tag{1}$$

The estimate follows the model and its uncertainty grows, by $Q$ at each step for a level: honestly saying that we know less. At the first new value the gain is large, and the filter catches up quickly.

Compare with filling the gap beforehand, by repeating the last value or interpolating: the filled numbers then look like measurements, the model believes them, and the uncertainty shrinks when it should grow. Interpolation also reads the value after the gap (2.8).

## The picture

Samples 100 to 129 removed. In the library and in NumPy a missing value is `NaN`.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] full = Column<double>("level.csv", 1), y = (double[])full.Clone(), t = Arange(300);
for (int i = 100; i < 130; i++) y[i] = double.NaN;
var filter = KalmanFilter.LocalLevel<double>(1, 9, y[0], 400);
double[] level = new double[300], spread = new double[300];
for (int i = 0; i < 300; i++) { filter.Predict(); filter.Update(y[i]); level[i] = filter.State[0]; spread[i] = 1.96 * Math.Sqrt(filter.Covariance[0, 0]); }
double[] x = t[60..180];
NewFigure(9, 4.5); FillBetween(x, level[60..180].Map(spread[60..180], (a, b) => a - b), level[60..180].Map(spread[60..180], (a, b) => a + b), Blue, 0.25);
Plot(x, level[60..180], Blue, 2, label: "filtered"); Plot(x, full[60..180], Gray, 1, "o", "data (100-129 hidden)", 3); Legend("upper left"); XLabel("t"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
foreach (int i in new[] { 99, 100, 114, 129, 130, 140 })
    Console.WriteLine($"t = {i}: level {level[i]:0.00}, half width of the band {spread[i]:0.00}");
```

```text
t = 99: level 55.62, half width of the band 3.12
t = 100: level 55.62, half width of the band 3.69
t = 114: level 55.62, half width of the band 8.21
t = 129: level 55.62, half width of the band 11.18
t = 130: level 52.18, half width of the band 5.22
t = 140: level 48.77, half width of the band 3.13
```

## Check

During the gap the variance must grow by exactly $Q=1$ per step.

```ndsharp
double V(int i) => Math.Pow(spread[i] / 1.96, 2);
Check(Enumerable.Range(101, 29).All(i => Math.Abs(V(i) - V(i - 1) - 1) < 1e-9), "variance grows by Q");
Console.WriteLine($"variance before the gap {V(99):0.00}, at its end {V(129):0.00}");
```

```text
variance before the gap 2.54, at its end 32.54
```

### Answer

The level stays at its last estimate, 55.62, and the half width of the 95 % band grows from 3.12 to 11.18 over the thirty missing samples (the variance rises by exactly $Q=1$ each step). The first new value brings the estimate to 52.18 and halves the band; ten samples later it is back to 3.13.

## Limits

Assumes the gap has nothing to do with the values. A sensor that fails when readings are high gives a biased picture that no filter repairs.

## Exercises

1. What is the forecast during the gap?
2. Irregularly spaced samples: how would $Q$ depend on the distance $\Delta t$?

### Solutions

1. The last filtered level, with a growing variance.
2. Proportionally: $Q\,\Delta t$ for a random walk.

## Summary

- Missing value: predict only.
- The uncertainty grows, as it should.
