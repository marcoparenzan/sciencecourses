# 7.3 Stationarity and invertibility

**Question.** Which coefficients make sense, and why do two different $\theta$ give the same data?

**You need:** 7.2, 3.4. **You get:** the two conditions on the coefficients.

## The idea

Write (1) of 7.2 with the backshift $B$ (3.3): $\phi(B)y_t = c + \theta(B)e_t$.

- **Stationary**: all roots of $\phi(z)=1-\phi_1z-\dots$ lie **outside** the unit circle. Then $y_t = \mu + \sum_j \psi_j e_{t-j}$ with $\sum|\psi_j|<\infty$: old shocks fade.
- **Invertible**: all roots of $\theta(z) = 1+\theta_1 z+\dots$ lie outside the unit circle. Then the shock can be recovered from the past: $e_t = \sum_j \pi_j (y_{t-j}-\mu)$ with weights that fade.

An MA(1) with $\theta$ and one with $1/\theta$ have the same autocorrelations (7.1). Only the invertible one lets us compute today's shock from what we have seen, so that is the one we keep.

## The picture

Recover the shocks from the data with $e_t = y_t-\mu-\theta e_{t-1}$, starting from the wrong value $e_0=0$. With $\theta=0.8$ and with $1/\theta=1.25$.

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

double[] y = Column<double>("ma1.csv", 1);
double[] Shocks(double theta) { var e = new double[60]; for (int t = 1; t < 60; t++) e[t] = y[t] - 10 - theta * e[t - 1]; return e; }
NewFigure(9, 5);
Subplot(2, 1, 1); Plot(Arange(60), Shocks(0.8), Blue, 1.5); Title("theta = 0.8: invertible");
Subplot(2, 1, 2); Plot(Arange(60), Shocks(1.25), Orange, 1.5); Title("theta = 1.25: the error of the start explodes"); XLabel("t");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

The library tests the conditions without computing roots (the step-down of Levinson).

```ndsharp
static void Conditions<T>(string phi1, string phi2) where T : IFloatingPointIeee754<T>
{
    T[] phi = [T.Parse(phi1, CultureInfo.InvariantCulture), T.Parse(phi2, CultureInfo.InvariantCulture)];
    Console.WriteLine($"{typeof(T).Name,-9} phi = ({phi1}, {phi2}): stationary {ArimaEstimation.IsStationary<T>(phi)}");
}
Conditions<double>("1.2", "-0.5");
Conditions<double>("0.5", "0.6");
Conditions<double>("0.5", "0.5");
Conditions<Decimal64>("0.5", "0.5");
Console.WriteLine($"theta = 0.8 invertible: {ArimaEstimation.IsInvertible<double>([0.8])}; theta = 1.25: {ArimaEstimation.IsInvertible<double>([1.25])}");
Console.WriteLine($"last shock recovered with 0.8: {Shocks(0.8)[^1]:0.00}; with 1.25: {Shocks(1.25)[^1]:0.0e0}");
```

```text
Double    phi = (1.2, -0.5): stationary True
Double    phi = (0.5, 0.6): stationary False
Double    phi = (0.5, 0.5): stationary False
Decimal64 phi = (0.5, 0.5): stationary False
theta = 0.8 invertible: True; theta = 1.25: False
last shock recovered with 0.8: 1.29; with 1.25: -1.8e5
```

## Check

For ARMA(1,1) the weights are $\psi_j = (\phi+\theta)\phi^{j-1}$. Compare with the response to one unit shock.

```ndsharp
double[] response = new double[10];
for (int t = 0; t < 10; t++) { double e = t == 0 ? 1 : 0, before = t == 1 ? 1 : 0; response[t] = (t > 0 ? 0.7 * response[t - 1] : 0) + e + 0.5 * before; }
Check(Enumerable.Range(1, 9).All(j => Math.Abs(response[j] - 1.2 * Math.Pow(0.7, j - 1)) < 1e-12), "psi weights");
Console.WriteLine(string.Join("  ", response.Take(6).Select(v => $"{v:0.000}")));
```

```text
1.000  1.200  0.840  0.588  0.412  0.288
```

### Answer

Stationary: old shocks fade. Invertible: shocks can be computed from the past. Starting from a wrong $e_0$, after 59 steps $\theta=0.8$ has forgotten the mistake (last shock 1.29), while $1.25$ has multiplied it into $-1.8\cdot10^5$.

## Limits

A root near the circle is legal but troublesome: estimates become unstable and forecasts revert very slowly. A root of $\theta(z)$ on the circle often means the series was differenced once too many.

## Exercises

1. Is $\phi=1$ stationary?
2. Difference white noise once: which MA results, and is it invertible?

### Solutions

1. No: its root is on the circle, it is the random walk.
2. $e_t-e_{t-1}$, an MA(1) with $\theta=-1$: not invertible.

## Summary

- Stationary: old shocks fade.
- Invertible: shocks can be recovered.
