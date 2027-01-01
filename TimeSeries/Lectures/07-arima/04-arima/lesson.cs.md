# 7.4 ARIMA: differences and forecasts

**Question.** The series has no fixed mean. Can ARMA still be used?

**You need:** 7.2, 3.3. **You get:** the model for series that wander.

## The idea

Difference until it is stationary, model that, then add the differences back. **ARIMA(p,d,q)** means

$$\phi(B)\,(1-B)^d y_t = c + \theta(B)\,e_t \tag{1}$$

The I is for **integrated**: summing undoes differencing. Usually $d$ is 0, 1 or 2.

Forecasts behave according to $d$: with $d=0$ they return to the mean; with $d=1$ they settle on a level, or on a straight line if $c\ne0$; and the uncertainty then grows without limit, as for a random walk.

Choose $d$ with the plot, the ACF and the tests of 3.4, and do not overdo it.

## The picture

A **simulated** ARIMA(1,1,1) with $\phi=0.6$, $\theta=0.3$, $c=0.2$: the series and its first difference.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

// Bars for a correlogram, with the approximate 95 % band of white noise.
static void Correlogram(int rows, int cols, int index, double[] values, int n, string title)
{
    var k = Arange(values.Length - 1).Map(i => i + 1);
    var band = 1.96 / Math.Sqrt(n);
    Subplot(rows, cols, index); Bar(k, values[1..], color: Blue, width: 0.5); Plot(k, k.Map(_ => band), Gray, 1, "--"); Plot(k, k.Map(_ => -band), Gray, 1, "--"); YLim(-0.6, 1); Title(title);
}

double[] y = Column<double>("integrated.csv", 1);
double[] w = SeriesStatistics.Difference<double>(y, 1);
NewFigure(9, 5.5);
Subplot(2, 1, 1); Plot(Arange(400), y, Blue, 1); Title("y");
Subplot(2, 1, 2); Plot(Arange(399), w, Orange, 1); Title("first difference"); XLabel("t");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

The KPSS test before and after differencing, then the model and its forecast. The model is fitted to the differences, so that $c$ is estimated.

```ndsharp
Console.WriteLine($"KPSS of y {Stationarity.Kpss<double>(y).Statistic:0.00}, of the difference {Stationarity.Kpss<double>(w).Statistic:0.00} (5 % limit 0.463)");
var model = ArimaEstimation.Fit<double>(w, 1, 0, 1).Model;
Console.WriteLine($"c = {model.Constant:0.000}, phi = {model.Phi[0]:0.000}, theta = {model.Theta[0]:0.000}, innovation variance {model.InnovationVariance:0.00}");
double[] future = model.Forecast(w, 30);
double[] path = new double[30];
double level = y[^1];
for (int h = 0; h < 30; h++) path[h] = level += future[h];
NewFigure(9, 4.2); Plot(Arange(100).Map(i => i + 300), y[300..], Gray, 1, label: "data"); Plot(Arange(30).Map(i => i + 400), path, Blue, 2, label: "forecast"); Legend("upper left"); XLabel("t"); ShowFigure();
Console.WriteLine($"last value {y[^1]:0.00}; forecast 1: {path[0]:0.00}, 10: {path[9]:0.00}, 30: {path[29]:0.00}; slope at the end {future[29]:0.000}");
```

```text
KPSS of y 6.64, of the difference 0.08 (5 % limit 0.463)
c = 0.241, phi = 0.541, theta = 0.368, innovation variance 0.93
```

![Figure 2](lesson.cs_images/cell-006-1.png)

```text
last value 315.36; forecast 1: 314.52, 10: 317.65, 30: 328.15; slope at the end 0.525
```

## Check

Far ahead the slope is $c/(1-\phi)$.

```ndsharp
Check(Abs(future[29] - model.Constant / (1 - model.Phi[0])) < 1e-4, "slope of the far forecast");
Console.WriteLine($"{model.Constant / (1 - model.Phi[0]):0.000} per step, the recipe has {0.2 / 0.4:0.000}");
```

```text
0.525 per step, the recipe has 0.500
```

### Answer

Yes, on the differences. KPSS falls from 6.64 to 0.08. The fit gives $\phi=0.54$, $\theta=0.37$, $c=0.241$ (recipe 0.6, 0.3, 0.2), so the forecast turns into a line rising by 0.525 per step: 314.5 after one step, 328.2 after thirty, from a last value of 315.4.

## Limits

The drift is estimated from the average change, so it is very uncertain, and it is extrapolated for ever. In the library, `Fit` with $d>0$ leaves the constant at zero: to keep a drift, fit the differences, as here.

## Exercises

1. Which ARIMA is a random walk? And with drift?
2. What sign of over-differencing would you look for?

### Solutions

1. ARIMA(0,1,0); with drift, the same with $c\ne0$.
2. A lag-1 autocorrelation near −0.5 in the differences, and an MA root near the circle.

## Summary

- Difference, model, add back.
- $d$ decides the shape of the far forecast.
