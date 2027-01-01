# 7.9 Seasonal ARIMA

**Question.** The season is there, but it is not the same every year. How does ARIMA handle it?

**You need:** 7.4, 5.1. **You get:** ARIMA for a season that changes.

## The idea

Add a second set of differences and coefficients at the seasonal lag $m$, **ARIMA(p,d,q)(P,D,Q)$_m$**:

$$\phi(B)\,\Phi(B^m)\,(1-B)^d(1-B^m)^D y_t = \theta(B)\,\Theta(B^m)\,e_t \tag{1}$$

The polynomials **multiply**, so few coefficients reach far. The best known member, from Box and Jenkins' airline data, is $(0,1,1)(0,1,1)_{12}$:

$$(1-B)(1-B^{12})y_t = (1+\theta B)(1+\Theta B^{12})e_t \tag{2}$$

two coefficients that produce an MA with terms at lags 1, 12 and 13. It tracks a trend and a season that both drift.

## The picture

**Simulated** monthly data from (2) with $\theta=-0.4$, $\Theta=-0.6$: the series, and after both differences.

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

double[] y = Column<double>("airline.csv", 1);
double[] w = SeriesStatistics.Difference<double>(SeriesStatistics.Difference<double>(y, 1), 12);
NewFigure(9, 6);
Subplot(2, 1, 1); Plot(Arange(144), y, Blue, 1.2); Title("y");
Correlogram(2, 1, 2, SeriesStatistics.Acf<double>(w, 24), w.Length, "ACF after both differences");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

Fit on the first ten years and forecast the last two. The library maximises the exact likelihood; the Python twin uses the **conditional sum of squares** (shocks before the start set to zero), so the coefficients differ a little.

```ndsharp
double[] train = y[..120], test = y[120..];
var fit = ArimaEstimation.FitSeasonal<double>(train, 0, 1, 1, 0, 1, 1, 12);
double[] forecast = fit.Forecast(train, 24);
Console.WriteLine($"theta = {fit.Theta[0]:0.000}, seasonal theta = {fit.SeasonalTheta[0]:0.000}");
Console.WriteLine($"MAE over 24 months: seasonal ARIMA {Accuracy.Mae<double>(test, forecast):0.00}, seasonal naive {Accuracy.Mae<double>(test, ReferenceForecasts.SeasonalNaive<double>(train, 12, 24)):0.00}");
NewFigure(9, 4.2); Plot(Arange(144), y, Gray, 1, label: "data"); Plot(Arange(24).Map(i => i + 120), forecast, Blue, 2, label: "forecast"); Legend("upper left"); XLabel("month"); ShowFigure();
```

```text
theta = -0.439, seasonal theta = -0.526
MAE over 24 months: seasonal ARIMA 2.62, seasonal naive 10.04
```

![Figure 2](lesson.cs_images/cell-006-1.png)

## Check

The multiplied MA has exactly the terms of (2).

```ndsharp
double[] ma = fit.Expanded.Theta;
Check(ma.Length == 13 && Abs(ma[12] - fit.Theta[0] * fit.SeasonalTheta[0]) < 1e-12 && ma[5] == 0, "product of the polynomials");
Console.WriteLine($"lag 1 {ma[0]:0.000}, lag 12 {ma[11]:0.000}, lag 13 {ma[12]:0.000}");
```

```text
lag 1 -0.439, lag 12 -0.526, lag 13 0.231
```

### Answer

With two differences and two MA coefficients. The fit on ten years finds $\theta=-0.44$ and $\Theta=-0.53$ (recipe −0.4 and −0.6); over the next two years its mean absolute error is 2.6, against 10.0 for the seasonal naive forecast.

## Limits

Ten years give only nine seasonal differences per month: seasonal coefficients are uncertain. Multiplicative data needs a log first (1.13). Long periods, such as 8760 hours, are out of reach: use other tools.

## Exercises

1. How many observations are lost by $(1-B)(1-B^{12})$?
2. Which simple forecast is ARIMA(0,0,0)(0,1,0)$_{12}$?

### Solutions

1. 13.
2. The seasonal naive forecast.

## Summary

- Differences and coefficients at the season too.
- The airline model: two numbers.
