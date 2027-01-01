# 4.5 The damped trend

**Question.** Should a recent climb be extended for ever?

**You need:** 4.4. **You get:** a trend that fades with the horizon.

## The idea

Gardner and McKenzie (1985) add a factor $0<\phi<1$ that shrinks the slope at every step:

$$\hat y_{t|t-1} = \ell_{t-1} + \phi\, b_{t-1} \tag{1}$$
$$\hat y_{T+h} = \ell_T + (\phi + \phi^2 + \dots + \phi^h)\, b_T \;\xrightarrow{h\to\infty}\; \ell_T + \frac{\phi}{1-\phi}\, b_T \tag{2}$$

The forecast bends and flattens towards a finite value. $\phi=1$ is Holt; $\phi=0$ forgets the slope at once.

Damping is a modest assumption with a good record: few things grow at the same rate for ever. Typical values lie between 0.8 and 0.98.

## The picture

A **simulated** adoption curve that slows down. Fit on the first 60 points, forecast 60.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] y = Column<double>("saturating.csv", 1), t = Arange(120);
NewFigure(9, 4.5); Plot(t, y, Gray, 1, label: "data");
foreach (var (phi, color) in new[] { (1.0, Orange), (0.98, Blue), (0.9, Green) })
    Plot(t[60..], ExponentialSmoothing.Holt<double>(y[..60], 0.4, 0.2, 60, phi).Forecast, color, 2, label: $"phi {phi}");
Legend("upper left"); XLabel("t"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
static void Damping<T>() where T : IFloatingPointIeee754<T>
{
    T[] v = Column<T>("saturating.csv", 1);
    T a = T.CreateChecked(0.4), b = T.CreateChecked(0.2);
    foreach (var text in new[] { "1", "0.98", "0.9", "0.5" })
    {
        T phi = T.Parse(text, CultureInfo.InvariantCulture);
        var f = ExponentialSmoothing.Holt<T>(v.AsSpan(0, 60), a, b, 60, phi).Forecast;
        Console.WriteLine($"{typeof(T).Name,-9} phi {text,-4}: at 60 steps {double.CreateChecked(f[^1]),6:0.0}, MAE {double.CreateChecked(Accuracy.Mae<T>(v.AsSpan(60), f)):0.00}");
    }
}
Damping<double>(); Damping<Decimal64>();
```

```text
Double    phi 1   : at 60 steps  102.6, MAE 2.03
Double    phi 0.98: at 60 steps   93.3, MAE 3.07
Double    phi 0.9 : at 60 steps   85.6, MAE 7.62
Double    phi 0.5 : at 60 steps   84.0, MAE 9.04
Decimal64 phi 1   : at 60 steps  102.6, MAE 2.03
Decimal64 phi 0.98: at 60 steps   93.3, MAE 3.07
Decimal64 phi 0.9 : at 60 steps   85.6, MAE 7.62
Decimal64 phi 0.5 : at 60 steps   84.0, MAE 9.04
```

## Check

Far ahead the damped forecast must reach the limit of equation (2).

```ndsharp
var fit = ExponentialSmoothing.Holt<double>(y[..60], 0.4, 0.2, 500, 0.9);
double limit = fit.Level + 0.9 * fit.Trend / (1 - 0.9);
Console.WriteLine($"forecast at 500 steps {fit.Forecast[^1]:0.000}, limit {limit:0.000}");
Check(Abs(fit.Forecast[^1] - limit) < 1e-9, "the limit");
```

```text
forecast at 500 steps 85.572, limit 85.572
```

### Answer

Not automatically, and not never. Here the linear trend happens to do best: at 60 steps it reaches 102.6 with MAE 2.03, while $\phi=0.98$ stops at 93.3 (MAE 3.07) and $\phi=0.9$ at 85.6 (MAE 7.62). The slope estimated at step 60 was already small, and damping cut what little was left. Damping is a good habit, not a law.

## Limits

The ceiling of the damped forecast comes from $\phi$ and the last slope, not from knowledge of the process. A true saturation level, if known, is better used directly.

## Exercises

1. With $\phi=0.9$ and $b_T=1$, how far above $\ell_T$ can the forecast go?
2. Why does damping matter little at $h=1$?

### Solutions

1. $0.9/0.1 = 9$ units.
2. At one step only $\phi\,b$ is used, and $\phi$ is near 1.

## Summary

- $\phi$ makes the trend fade.
- Often safer than a straight line at long horizons, and to be tested like any other choice.
