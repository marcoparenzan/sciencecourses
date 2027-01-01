# 7.6 Maximum likelihood

**Question.** Among all pairs $(\phi,\theta)$, which makes the observed series most probable?

**You need:** 7.5, 6.7. **You get:** the standard estimate of an ARMA.

## The idea

An ARMA is a state space model (6.1). The Kalman filter therefore gives, for any coefficients, the one-step errors $v_t$ and their variances, and with them the **exact Gaussian likelihood**, formula (1) of 6.7. Maximise it over $\phi$ and $\theta$.

There is no closed solution: a numerical search is needed. The library uses the **Nelder-Mead** simplex, restricted to the stationary and invertible region, and reports

$$\mathrm{AIC} = 2k - 2\ln L \tag{1}$$

with $k$ the number of parameters (noise variance included). The mean is a parameter when $d=0$.

## The picture

The log-likelihood surface seen along two cuts, through the true values.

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

double[] y = Column<double>("arma11.csv", 1);
double mean = y.Average();
double[] centred = y.Map(v => v - mean);
double[] grid = Arange(37).Map(i => -0.9 + i * 0.05);
NewFigure(9, 4.2);
Subplot(1, 2, 1); Plot(grid, grid.Map(p => ArimaEstimation.LogLikelihood<double>(centred, [p], [0.5]).LogLikelihood), Blue, 2); Title("along phi (theta = 0.5)"); XLabel("phi");
Subplot(1, 2, 2); Plot(grid, grid.Map(q => ArimaEstimation.LogLikelihood<double>(centred, [0.7], [q]).LogLikelihood), Orange, 2); Title("along theta (phi = 0.7)"); XLabel("theta");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
static void Ml<T>(int length) where T : struct, IFloatingPointIeee754<T>
{
    T[] y = Column<T>("arma11.csv", 1)[..length];
    var fit = ArimaEstimation.Fit<T>(y, 1, 0, 1);
    var hr = ArimaModel.FitHannanRissanen<T>(y, 1, 0, 1);
    Console.WriteLine($"{typeof(T).Name,-9} n = {length}: likelihood phi {double.CreateChecked(fit.Model.Phi[0]):0.000}, theta {double.CreateChecked(fit.Model.Theta[0]):0.000}" +
        $" (AIC {double.CreateChecked(fit.Aic):0.0}); Hannan-Rissanen phi {double.CreateChecked(hr.Phi[0]):0.000}, theta {double.CreateChecked(hr.Theta[0]):0.000}");
}
Ml<double>(600); Ml<double>(100); Ml<Decimal64>(100);
```

```text
Double    n = 600: likelihood phi 0.682, theta 0.547 (AIC 1739.2); Hannan-Rissanen phi 0.707, theta 0.510
Double    n = 100: likelihood phi 0.462, theta 0.750 (AIC 284.1); Hannan-Rissanen phi 0.600, theta 0.613
Decimal64 n = 100: likelihood phi 0.462, theta 0.750 (AIC 284.1); Hannan-Rissanen phi 0.600, theta 0.613
```

## Check

How variable are the two estimators? Forty fresh **simulated** series of 100 values each.

```ndsharp
var random = new Random(5);
var ml = new List<double>(); var quick = new List<double>();
for (int run = 0; run < 40; run++)
{
    double[] s = Simulation.Arma<double>(random, 100, 0, [0.7], [0.5], 1);
    ml.Add(ArimaEstimation.Fit<double>(s, 1, 0, 1).Model.Theta[0]);
    quick.Add(ArimaModel.FitHannanRissanen<double>(s, 1, 0, 1, 10).Theta[0]);
}
double Rmse(List<double> v) => Math.Sqrt(v.Average(x => (x - 0.5) * (x - 0.5)));
Console.WriteLine($"root mean square error of theta: likelihood {Rmse(ml):0.000}, Hannan-Rissanen {Rmse(quick):0.000}");
Check(Rmse(ml) < 0.2 && Rmse(quick) < 0.2, "both estimators are usable");
```

```text
root mean square error of theta: likelihood 0.103, Hannan-Rissanen 0.095
```

### Answer

The pair with the largest likelihood: on 600 values $\phi=0.682$, $\theta=0.547$. On the first 100 values the two methods disagree more (0.46/0.75 against 0.60/0.61, recipe 0.7/0.5). In the experiment with 40 series of 100 values the errors of $\theta$ were about equal: 0.103 for likelihood and 0.095 for Hannan-Rissanen in C# (0.096 and 0.111 on the Python series). The superiority of maximum likelihood is a large-sample result; 40 short series do not show it.

## Limits

A numerical search can stop at a local maximum; compare with a second starting point when in doubt. Gaussian errors are assumed, though the estimate stays reasonable for moderately non-normal ones.

## Exercises

1. Why can the noise variance be left out of the search?
2. Why restrict the search to invertible models?

### Solutions

1. For given $\phi,\theta$ it has a closed form, the average of $v_t^2/S_t$.
2. The other solutions have the same likelihood (7.1) and could not be told apart.

## Summary

- Kalman filter gives the exact likelihood.
- Search it; best in large samples, not always in small ones.
