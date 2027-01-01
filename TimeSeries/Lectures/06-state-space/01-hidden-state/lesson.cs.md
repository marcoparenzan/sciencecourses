# 6.1 Hidden state and measurement

**Question.** What we record is not quite what is going on. How do we write both down?

**You need:** 1.4, 2.1. **You get:** the two equations of a state space model.

## The idea

A **state space model** separates two things:

$$\text{state: } x_t = F\,x_{t-1} + w_t, \quad w_t\sim N(0,Q) \tag{1}$$
$$\text{measurement: } y_t = H\,x_t + v_t, \quad v_t\sim N(0,R) \tag{2}$$

The **state** $x_t$ is what evolves: a level, a level and a slope, a position and a speed. We never see it. The **measurement** $y_t$ is a noisy view of it.

$Q$ is how much the world changes by itself; $R$ is how bad the instrument is. Their ratio decides everything that follows: when $Q$ is large compared with $R$, trust the new measurement; when it is small, trust the past.

Trends, seasons, ARMA models and many others can be written in this form, and one algorithm serves them all.

## The picture

The simplest case, $F=H=1$, on **simulated** data with $Q=1$ and $R=9$.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] y = Column<double>("level.csv", 1), x = Column<double>("level.csv", 2), t = Arange(300);
NewFigure(9, 4.5); Plot(t, y, Gray, 0.8, "o", "measurement y", 3); Plot(t, x, Black, 2, label: "state x"); Legend("upper left"); XLabel("t"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

Because this data is simulated we know the state, and can recover the two variances.

```ndsharp
static void Variances<T>() where T : IFloatingPointIeee754<T>
{
    T[] y = Column<T>("level.csv", 1), x = Column<T>("level.csv", 2);
    T[] w = SeriesStatistics.Difference<T>(x, 1), v = y.Zip(x, (a, b) => a - b).ToArray();
    Console.WriteLine($"{typeof(T).Name,-9} Q from the state changes {double.CreateChecked(SeriesStatistics.Autocovariance<T>(w, 0)[0]):0.00}, " +
        $"R from measurement minus state {double.CreateChecked(SeriesStatistics.Autocovariance<T>(v, 0)[0]):0.00}");
}
Variances<double>(); Variances<Decimal64>();
```

```text
Double    Q from the state changes 1.18, R from measurement minus state 8.98
Decimal64 Q from the state changes 1.18, R from measurement minus state 8.98
```

## Check

Without knowing the state: $\nabla y_t = w_t + v_t - v_{t-1}$, so $\mathrm{Var}(\nabla y) = Q + 2R$ and the lag-1 autocovariance is $-R$.

```ndsharp
double[] d = SeriesStatistics.Difference<double>(y, 1);
double[] c = SeriesStatistics.Autocovariance<double>(d, 1);
double r = -c[1], q = c[0] - 2 * r;
Console.WriteLine($"from y alone: Q = {q:0.00}, R = {r:0.00}");
Check(Abs(r - 9) < 2.5 && q > 0 && q < 3, "close to 1 and 9");
```

```text
from y alone: Q = 2.59, R = 8.03
```

### Answer

We write what **evolves** and what is **seen** as two equations. With the truth column, the changes of the state have variance 1.18 and the measurement errors 8.98 (recipe: 1 and 9). From $y$ alone the same method of moments gives $R=8.03$ but $Q=2.59$: the small variance is hard to separate from the large one. Lesson 6.7 does better.

## Limits

The state is a modelling choice, not a thing found in the data. With real data the truth column does not exist.

## Exercises

1. Write position and speed with constant speed as $F$ and $H$.
2. What does $R=0$ mean?

### Solutions

1. $x=(s, v)^\top$, $F=\begin{pmatrix}1&1\\0&1\end{pmatrix}$, $H=(1, 0)$.
2. A perfect instrument: the measurement is the observed part of the state.

## Summary

- A hidden state that evolves, seen through noise.
- $Q$ and $R$ say what to trust.
