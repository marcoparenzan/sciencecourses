# 12.2 Estimating the effect of an event

**Question.** How large were the effects of the new price and of the advertisement, and how sure can we be?

**You need:** 12.1, 7.6. **You get:** the size of an effect with its standard error.

## The idea

Equation (1) of 12.1 is a **regression with ARMA errors**:

$$y_t = \beta_0 + \beta_1 x_{1t} + \beta_2 x_{2t} + N_t, \qquad N_t = \phi N_{t-1} + e_t \tag{1}$$

Ordinary least squares gives reasonable $\beta$ but **wrong standard errors**: it counts 300 independent values, and with memory there are far fewer. The cure: apply to the series **and** to the regressors the filter that whitens the noise,

$$y_t - \phi y_{t-1} = \beta\,(x_t - \phi x_{t-1}) + e_t \tag{2}$$

and then do least squares. $\phi$ is unknown, so it is chosen by maximum likelihood, with $\beta$ solved at every trial.

## The picture

The autocorrelation left after a plain least squares fit.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] y = Column<double>("campaign.csv", 1);
int n = y.Length;
double[] one = Arange(n).Map(_ => 1.0);
double[] step = Interventions.Step<double>(n, 120), fade = Interventions.Decay<double>(n, 200, 0.7);
var plain = RegressionArima.Fit<double>(y, [one, step, fade], 0, 0);
double[] r = SeriesStatistics.Acf<double>(plain.Noise, 15);
NewFigure(9, 3.6); Bar(Arange(15).Map(i => i + 1), r[1..], color: Blue, width: 0.5); Title("residuals of least squares"); XLabel("lag"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

Least squares, then with AR(1) noise.

```ndsharp
var fit = RegressionArima.Fit<double>(y, [one, step, fade], 1, 0);
string[] names = ["level", "new price", "advertisement"];
for (int i = 0; i < 3; i++)
    Console.WriteLine($"{names[i],-14} least squares {plain.Coefficients[i],6:0.0} ± {plain.StandardErrors[i]:0.0}    with AR(1) noise {fit.Coefficients[i],6:0.0} ± {fit.StandardErrors[i]:0.0}");
Console.WriteLine($"phi {fit.Phi[0]:0.00}, noise sd {Math.Sqrt(fit.InnovationVariance):0.00}, AIC {plain.Aic:0.0} -> {fit.Aic:0.0}");
```

```text
level          least squares   99.9 ± 0.3    with AR(1) noise   99.8 ± 0.6
new price      least squares   10.5 ± 0.4    with AR(1) noise   10.7 ± 0.8
advertisement  least squares   30.6 ± 2.6    with AR(1) noise   29.3 ± 2.9
phi 0.57, noise sd 2.92, AIC 1620.1 -> 1505.4
```

## Check

The recipe used 12 and 30. Both must lie within two standard errors, and the rest must be white (7.7). The same fit in `Decimal64`.

```ndsharp
static void Typed<T>() where T : struct, IFloatingPointIeee754<T>
{
    T[] y = Column<T>("campaign.csv", 1);
    int n = y.Length;
    T[] one = Enumerable.Repeat(T.One, n).ToArray();
    var fit = RegressionArima.Fit<T>(y, [one, Interventions.Step<T>(n, 120), Interventions.Decay<T>(n, 200, T.CreateChecked(0.7))], 1, 0);
    var e = Enumerable.Range(1, n - 1).Select(t => fit.Noise[t] - fit.Phi[0] * fit.Noise[t - 1]).ToArray();
    T[] r = SeriesStatistics.Acf<T>(e, 10);
    double q = Enumerable.Range(1, 10).Sum(k => Math.Pow(double.CreateChecked(r[k]), 2) / (e.Length - k)) * e.Length * (e.Length + 2);
    Console.WriteLine($"{typeof(T).Name,-9} price {double.CreateChecked(fit.Coefficients[1]):0.0}, advertisement {double.CreateChecked(fit.Coefficients[2]):0.0}; Ljung-Box Q(10) = {q:0.0} (5 % limit 16.9)");
    Check(Math.Abs(double.CreateChecked(fit.Coefficients[1]) - 12) < 2 * double.CreateChecked(fit.StandardErrors[1]), "price effect within two errors");
    Check(Math.Abs(double.CreateChecked(fit.Coefficients[2]) - 30) < 2 * double.CreateChecked(fit.StandardErrors[2]), "advertisement within two errors");
}
Typed<double>(); Typed<Decimal64>();
```

```text
Double    price 10.7, advertisement 29.3; Ljung-Box Q(10) = 13.9 (5 % limit 16.9)
Decimal64 price 10.7, advertisement 29.3; Ljung-Box Q(10) = 13.9 (5 % limit 16.9)
```

### Answer

The price added $10.7 \pm 0.8$ orders a day and the advertisement $29.3 \pm 2.9$ on its first day; the recipe used 12 and 30. Plain least squares gives almost the same sizes but claims $\pm 0.4$ for the price, **half** the honest uncertainty. The model with AR(1) noise ($\phi = 0.57$) lowers the AIC from 1620 to 1505 and leaves white residuals (Q = 13.9).

## Limits

The shape and $\delta = 0.7$ were given; choosing them from the same data makes the standard errors optimistic. The model assumes the event did not change the memory or the spread of the noise.

## Exercises

1. Why do the standard errors of a step grow when $\phi$ grows?
2. How would you test whether the effect of the price is fading too?

### Solutions

1. The noise wanders more slowly, and a wandering level looks like a change of level.
2. Add a fading regressor at day 120 and see whether its coefficient differs from zero.

## Summary

- An event is a regressor; the noise is an ARMA.
- Whiten both, then least squares: honest errors.
