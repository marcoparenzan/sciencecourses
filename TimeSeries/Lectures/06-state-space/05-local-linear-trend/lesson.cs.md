# 6.5 The local linear trend

**Question.** How does a filter estimate a speed that it never measures?

**You need:** 6.3, 4.4. **You get:** a state with two components.

## The idea

The state holds level and slope:

$$x_t = \begin{pmatrix}\mu_t\\ \beta_t\end{pmatrix}, \quad F = \begin{pmatrix}1&1\\0&1\end{pmatrix}, \quad H = \begin{pmatrix}1&0\end{pmatrix} \tag{1}$$

Only the level is measured. The slope is learnt from the **covariance** between the two: after a prediction, an error in the slope has already produced an error in the level, so a surprise in the level corrects both. The gain is a vector, one entry per state.

Forecasting $h$ steps ahead is running (1) without updates: $\hat y_{T+h} = \mu_T + h\,\beta_T$, with a variance that grows quickly because the slope itself is uncertain and keeps changing.

## The picture

Level and slope of the series whose slope changes twice (0.8, then −0.3, then 0.5).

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
var filter = KalmanFilter.LocalLinearTrend<double>(0.01, 0.01, 4, y[0], 0, 10000);
double[] level = new double[200], slope = new double[200], spread = new double[200];
for (int i = 0; i < 200; i++)
{
    filter.Predict(); filter.Update(y[i]);
    level[i] = filter.State[0]; slope[i] = filter.State[1]; spread[i] = 1.96 * Math.Sqrt(filter.Covariance[1, 1]);
}
NewFigure(9, 6);
Subplot(2, 1, 1); Plot(t, y, Gray, 1); Plot(t, level, Blue, 2); Title("level");
Subplot(2, 1, 2); FillBetween(t[5..], slope[5..].Map(spread[5..], (a, b) => a - b), slope[5..].Map(spread[5..], (a, b) => a + b), Blue, 0.25);
Plot(t[5..], slope[5..], Blue, 2); Plot(t, t.Map(i => i < 70 ? 0.8 : i < 130 ? -0.3 : 0.5), Black, 1, "--"); Title("slope, with the true one dashed"); XLabel("t");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
static void At<T>() where T : IFloatingPointIeee754<T>
{
    T[] y = Column<T>("trend.csv", 1);
    var f = KalmanFilter.LocalLinearTrend<T>(T.CreateChecked(0.01), T.CreateChecked(0.01), T.CreateChecked(4), y[0], T.Zero, T.CreateChecked(10000));
    var lines = new List<string>();
    for (int t = 0; t < 200; t++)
    {
        f.Predict(); f.Update(y[t]);
        if (t is 69 or 129 or 199) lines.Add($"t={t}: slope {double.CreateChecked(f.State[1]):0.00}");
    }
    Console.WriteLine($"{typeof(T).Name,-9} " + string.Join("   ", lines));
}
At<double>(); At<Decimal64>();
```

```text
Double    t=69: slope 1.01   t=129: slope -0.18   t=199: slope 0.56
Decimal64 t=69: slope 1.01   t=129: slope -0.18   t=199: slope 0.56
```

## Check

On an exact line the slope is found exactly.

```ndsharp
var exact = KalmanFilter.LocalLinearTrend<double>(0.01, 0.01, 4, 0, 0, 1e8);
for (int i = 0; i < 200; i++) { exact.Predict(); exact.Update(5 + 0.7 * i); }
Console.WriteLine($"level {exact.State[0]:0.000}, slope {exact.State[1]:0.000}");
Check(Abs(exact.State[1] - 0.7) < 1e-3, "slope recovered");
```

```text
level 144.300, slope 0.700
```

### Answer

Through the covariance between level and slope. The filter reads slopes of 1.01 at $t=69$, −0.18 at $t=129$ and 0.56 at the end, where the recipe has 0.8, −0.3 and 0.5: the right story, with noise and some delay. On an exact line it finds 0.700.

## Limits

A sharp change of slope is learnt gradually. The variances here were chosen by hand (6.7).

## Exercises

1. What happens with the slope noise set to 0?
2. Which gain entry corrects the slope?

### Solutions

1. The slope becomes constant and the filter behaves like a regression line that never forgets.
2. The second one.

## Summary

- Unmeasured states are learnt through covariances.
- One filter, any number of states.
