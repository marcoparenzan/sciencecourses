# 3.7 Autoregression

**Question.** How do we forecast a series from its own last few values?

**You need:** 3.2. **You get:** the AR(p) model and its forecasts.

## The idea

An **autoregression** of order $p$ is a regression of the series on its own past:

$$y_t - \mu = \varphi_1(y_{t-1}-\mu) + \dots + \varphi_p(y_{t-p}-\mu) + e_t \tag{1}$$

with $e_t$ white noise. Yule introduced it in 1927 to describe sunspot numbers.

It is **stationary** when shocks die out: for AR(1) this means $|\varphi_1|<1$; in general all roots of $1-\varphi_1 z-\dots-\varphi_p z^p$ lie outside the unit circle.

Forecasts are made by using (1) with zero for the future shocks, feeding each forecast back in. For a stationary model they glide towards $\mu$: far ahead, the past no longer helps.

An AR(2) with $\varphi_2<0$ can **oscillate** without any fixed season: a cycle.

## The picture

A **simulated** AR(2) with $\varphi = (1.2, -0.5)$, and forecasts of 30 steps from three points.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] y = Column<double>("ar2.csv", 1), t = Arange(600);
var model = ArModel.FitYuleWalker<double>(y[..450], 2);
NewFigure(9, 4.5); Plot(t[350..], y[350..], Gray, 1, label: "data");
foreach (int T in new[] { 450, 500, 550 }) Plot(t[T..(T + 30)], model.Forecast(y[..T], 30), Blue, 2);
Plot(t[350..], t[350..].Map(_ => model.Mean), Orange, 1, "--", "mean"); Legend("upper left"); XLabel("t"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
static void Fit<T>() where T : IFloatingPointIeee754<T>
{
    T[] v = Column<T>("ar2.csv", 1);
    var m = ArModel.FitYuleWalker<T>(v.AsSpan(0, 450), 2);
    var folds = RollingOrigin.Evaluate<T>(v, 450, 1, (past, h) => m.Forecast(past, h));
    var naive = RollingOrigin.Evaluate<T>(v, 450, 1, (past, h) => ReferenceForecasts.Naive<T>(past, h));
    Console.WriteLine($"{typeof(T).Name,-9} phi = ({double.CreateChecked(m.Phi[0]):0.000}, {double.CreateChecked(m.Phi[1]):0.000})  mean {double.CreateChecked(m.Mean):0.00}  " +
        $"MAE one step: AR {folds.Average(f => double.CreateChecked(f.Mae)):0.000}, naive {naive.Average(f => double.CreateChecked(f.Mae)):0.000}");
}
Fit<float>(); Fit<double>(); Fit<Decimal64>();
```

```text
Single    phi = (1.156, -0.454)  mean 9.78  MAE one step: AR 0.873, naive 0.995
Double    phi = (1.156, -0.454)  mean 9.78  MAE one step: AR 0.873, naive 0.995
Decimal64 phi = (1.156, -0.454)  mean 9.78  MAE one step: AR 0.873, naive 0.995
```

## Check

The true values are $(1.2,-0.5)$ and a mean of $3/(1-1.2+0.5)=10$.

```ndsharp
Check(Abs(model.Phi[0] - 1.2) < 0.1 && Abs(model.Phi[1] + 0.5) < 0.1 && Abs(model.Mean - 10) < 0.6, "the recipe is recovered");
Console.WriteLine($"stationary: {ArimaEstimation.IsStationary<double>(model.Phi)}");
```

```text
stationary: True
```

### Answer

With an autoregression. Here $\varphi = (1.156, -0.454)$ and mean 9.78, close to the recipe; one step ahead its MAE is 0.873 against 0.995 for the naive forecast, in `float`, `double` and `Decimal64` alike.

## Limits

Linear: the effect of yesterday does not depend on how high yesterday was. And it needs stationarity: difference first otherwise (part 7).

## Exercises

1. What is the forecast of an AR(1) with $\varphi=0$?
2. Is $\varphi=(0.5, 0.6)$ stationary?

### Solutions

1. The mean.
2. No: $0.5+0.6 > 1$, shocks grow.

## Summary

- AR regresses the series on its past.
- Forecasts return to the mean.
