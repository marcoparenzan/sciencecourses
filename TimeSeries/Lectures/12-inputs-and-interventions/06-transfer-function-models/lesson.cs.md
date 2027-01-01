# 12.6 Transfer function models and leading indicators

**Question.** Does knowing the boiler make the forecast of the temperature better?

**You need:** 12.5, 2.7. **You get:** a model with an input, and forecasts that use it.

## The idea

Writing all the $v_k$ is wasteful. A ratio of two short polynomials gives them all:

$$y_t = c + \frac{\omega_0 + \dots + \omega_s B^s}{1-\delta_1 B - \dots - \delta_r B^r}\,x_{t-b} + N_t \tag{1}$$

with $N_t$ an ARMA. From 12.5: delay $b$, a geometric tail $\Rightarrow r = 1$, one starting weight $\Rightarrow s = 0$. The **gain** $\sum\omega / (1-\sum\delta)$ is the long-run effect.

With delay $b$ the forecast up to $b$ steps ahead uses only inputs **already measured**: $x$ is a **leading indicator**. Further ahead, $x$ itself must be forecast or planned.

## The picture

The first 400 values: the model is estimated on the first 300, judged on the rest.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] x = Column<double>("heating.csv", 1), y = Column<double>("heating.csv", 2);
NewFigure(9, 3.6); Plot(Arange(y.Length), y, Gray, 1); Plot([300.0, 300.0], [y.Min(), y.Max()], Orange, 1.5); XLabel("t"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

$b=3$, $s=0$, $r=1$, AR(1) noise.

```ndsharp
static void Estimate<T>() where T : struct, IFloatingPointIeee754<T>
{
    var fit = TransferFunction.Fit<T>(Column<T>("heating.csv", 2).AsSpan(0, 300), Column<T>("heating.csv", 1), 3, 0, 1, 1, 0);
    Console.WriteLine($"{typeof(T).Name,-9} c {double.CreateChecked(fit.Constant):0.00}, omega {double.CreateChecked(fit.Omega[0]):0.000}, delta {double.CreateChecked(fit.Delta[0]):0.000}, phi {double.CreateChecked(fit.Phi[0]):0.00}, gain {double.CreateChecked(fit.Gain):0.00}");
}
Estimate<double>(); Estimate<Decimal64>();
```

```text
Double    c 4.89, omega 2.034, delta 0.690, phi 0.60, gain 6.55
Decimal64 c 4.89, omega 2.034, delta 0.690, phi 0.60, gain 6.55
```

## Check

Forecasts 1, 2 and 3 steps ahead from every origin after 300, against an autoregression that sees only $y$ (the rule of 2.7).

```ndsharp
var model = TransferFunction.Fit<double>(y.AsSpan(0, 300), x, 3, 0, 1, 1, 0);
double[] v = model.ImpulseResponse(x.Length);
double[] noise = Arange(y.Length).Map(t => y[(int)t] - model.Constant - Enumerable.Range(0, (int)t + 1).Sum(k => v[k] * x[(int)t - k]));
var alone = ArModel.FitYuleWalker<double>(y.AsSpan(0, 300), 3);
var with = new double[3]; var without = new double[3];
int origins = 0;
for (int t = 300; t + 3 <= y.Length; t++, origins++)
{
    var a = (model with { Noise = noise[..t] }).Forecast(x, 3);
    var b = alone.Forecast(y.AsSpan(0, t), 3);
    for (int h = 0; h < 3; h++) { with[h] += Math.Pow(y[t + h] - a[h], 2); without[h] += Math.Pow(y[t + h] - b[h], 2); }
}
for (int h = 0; h < 3; h++)
    Console.WriteLine($"{h + 1} ahead, RMSE: with the boiler {Math.Sqrt(with[h] / origins):0.00}, without {Math.Sqrt(without[h] / origins):0.00}");
Check(with.Zip(without, (a, b) => a < b).All(better => better), "the input helps at every step");
```

```text
1 ahead, RMSE: with the boiler 0.79, without 2.21
2 ahead, RMSE: with the boiler 0.91, without 3.08
3 ahead, RMSE: with the boiler 0.93, without 3.79
```

### Answer

Very much. One step ahead the error falls from 2.21 to 0.79, and three steps ahead from 3.79 to 0.93: with a delay of 3 the boiler already holds what the room will do. The fit recovers the recipe ($\omega = 2.03$, $\delta = 0.69$, gain 6.55 against 6.67). The Python cell, which estimates the noise by a simpler least squares, finds a slightly different $\phi$ and the same errors.

## Limits

The comparison is fair only because the delay is 3: at 4 steps the forecast would need an input not yet measured. An input that is itself hard to forecast can make the model worse than no input.

## Exercises

1. Which $b$, $r$, $s$ describe an effect that starts at once and stops after two samples?
2. With a delay of 0, what must be supplied to forecast one step ahead?

### Solutions

1. $b = 0$, $r = 0$, $s = 2$.
2. The input at the time being forecast: a plan or a forecast of it.

## Summary

- Delay, numerator and denominator describe the whole response.
- A delayed input is a leading indicator.
