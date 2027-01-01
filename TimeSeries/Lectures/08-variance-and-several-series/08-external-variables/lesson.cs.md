# 8.8 Regression with external variables

**Question.** Sales depend on the weather and on weekends. How to use that, and keep the memory too?

**You need:** 2.4, 7.7. **You get:** temperature, calendar and memory in one model.

## The idea

Regression on known inputs, with errors that follow a time series model:

$$y_t = \beta_0 + \beta^\top \mathbf z_t + u_t, \qquad u_t = \phi\, u_{t-1} + e_t \tag{1}$$

The inputs $\mathbf z_t$ explain what has a known cause; the autoregression keeps what is left over and persists. Ignoring the memory of $u_t$ leaves coefficients that are still reasonable but uncertainties that are much too small, and forecasts that waste information.

A simple estimate: least squares, then fit $\phi$ on the residuals, then least squares again on $y_t-\phi y_{t-1}$ against $\mathbf z_t - \phi\mathbf z_{t-1}$ (Cochrane and Orcutt, 1949).

To forecast $y$ we need the **future inputs**. The calendar is known; the temperature has to be forecast.

## The picture

**Simulated** daily sales with temperature and weekends.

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

double[] sales = Column<double>("sales.csv", 1), temp = Column<double>("sales.csv", 2), weekend = Column<double>("sales.csv", 3);
NewFigure(9, 5.5);
Subplot(2, 1, 1); Plot(Arange(730), sales, Blue, 0.8); Title("sales");
Subplot(2, 1, 2); Plot(Arange(730), temp, Orange, 0.8); Title("temperature"); XLabel("day");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

Fit on the first 600 days, keeping 130 to test.

```ndsharp
static (double[] Beta, double Phi) Fit(double[] y, double[] temp, double[] weekend, int n)
{
    double phi = 0;
    double[] beta = [];
    for (int step = 0; step < 4; step++)
    {
        var X = MathemaSharp.Arrays.NDArray<double>.Zeros(n - 1, 3);
        var target = new double[n - 1];
        for (int t = 1; t < n; t++)
        {
            X[t - 1, 0] = 1 - phi; X[t - 1, 1] = temp[t] - phi * temp[t - 1]; X[t - 1, 2] = weekend[t] - phi * weekend[t - 1];
            target[t - 1] = y[t] - phi * y[t - 1];
        }
        beta = MathemaSharp.LinearAlgebra.MatrixAlgebra.LeastSquares<double>(X, target);
        double[] u = Enumerable.Range(0, n).Select(t => y[t] - beta[0] - beta[1] * temp[t] - beta[2] * weekend[t]).ToArray();
        if (step == 0) Console.WriteLine($"plain regression:    intercept {beta[0]:0.0}, per degree {beta[1]:0.00}, weekend {beta[2]:0.0}, r1 of residuals {SeriesStatistics.Acf<double>(u, 1)[1]:0.00}");
        phi = SeriesStatistics.Acf<double>(u, 1)[1];
    }
    Console.WriteLine($"with AR(1) errors:   intercept {beta[0]:0.0}, per degree {beta[1]:0.00}, weekend {beta[2]:0.0}, phi {phi:0.00}");
    return (beta, phi);
}
var (beta, phi) = Fit(sales, temp, weekend, 600);
```

```text
plain regression:    intercept 50.2, per degree 2.00, weekend 15.2, r1 of residuals 0.69
with AR(1) errors:   intercept 49.0, per degree 2.06, weekend 15.4, phi 0.69
```

## Check

One day ahead on the last 130 days, and the same days forecast from day 599 with the temperature unknown (last year's value used as its forecast).

```ndsharp
double Fitted(int t, double degrees) => beta[0] + beta[1] * degrees + beta[2] * weekend[t];
double Mae(Func<int, double> f) => Enumerable.Range(600, 130).Average(t => Math.Abs(sales[t] - f(t)));
double lastError = sales[599] - Fitted(599, temp[599]);
Console.WriteLine($"one day ahead:  regression {Mae(t => Fitted(t, temp[t])):0.0}, plus memory {Mae(t => Fitted(t, temp[t]) + phi * (sales[t - 1] - Fitted(t - 1, temp[t - 1]))):0.0}, naive {Mae(t => sales[t - 1]):0.0}");
Console.WriteLine($"from day 599:   true temperature {Mae(t => Fitted(t, temp[t]) + Math.Pow(phi, t - 599) * lastError):0.0}, last year's temperature {Mae(t => Fitted(t, temp[t - 365]) + Math.Pow(phi, t - 599) * lastError):0.0}");
Check(Mae(t => Fitted(t, temp[t]) + phi * (sales[t - 1] - Fitted(t - 1, temp[t - 1]))) < Mae(t => Fitted(t, temp[t])), "the memory helps one day ahead");
```

```text
one day ahead:  regression 4.8, plus memory 4.3, naive 8.2
from day 599:   true temperature 4.9, last year's temperature 7.9
```

### Answer

Put the known causes in a regression and give the errors a memory. About 2 units per degree and 15 per weekend, with $\phi=0.69$. One day ahead the memory cuts the error from 4.8 to 4.3 (naive: 8.2). Over the whole test period the model with the true temperature errs by 4.9, with last year\'s temperature by 7.9: most of the difficulty is then the weather. (On a first test of only 30 days the memory seemed to hurt: so short a window proves nothing.)

## Limits

A backtest that uses the observed temperature overstates what will be achieved: use the forecast that would have been available (2.8). Effects need not be linear: heating and cooling both raise demand.

## Exercises

1. How would you code the day of the week?
2. What happens to the temperature coefficient if the season is also in the errors?

### Solutions

1. Six indicator columns, one day being the reference.
2. It takes more of the seasonal movement, or loses it, and becomes less reliable: temperature and season are nearly the same signal.

## Summary

- Known causes in the regression, memory in the errors.
- Future inputs must be forecast too.
