# 3.8 Yule-Walker and Levinson-Durbin

**Question.** Can the model be read off the correlogram?

**You need:** 3.7. **You get:** how the coefficients follow from the autocorrelations.

## The idea

Multiply the AR equation by $y_{t-k}-\mu$ and take expectations. The shock is uncorrelated with the past, so for $k=1..p$:

$$r_k = \varphi_1 r_{k-1} + \varphi_2 r_{k-2} + \dots + \varphi_p r_{k-p}, \qquad r_{-j}=r_j \tag{1}$$

These are the **Yule-Walker equations**: $p$ linear equations, $\Gamma\varphi=\gamma$. The matrix $\Gamma$ is **Toeplitz**, constant along each diagonal.

**Levinson-Durbin** uses that shape. It builds the order $k$ solution from order $k-1$ in $O(k)$ operations, $O(p^2)$ in all instead of $O(p^3)$. The new coefficient at each step, $\kappa_k$, lies between $-1$ and $1$, and the noise variance shrinks:

$$v_k = v_{k-1}(1-\kappa_k^2) \tag{2}$$

With the divisor $n$ of lesson 3.2 the estimated model is **always stationary**.

## The picture

Equation (2): the noise variance left after each order, on the **simulated** AR(2).

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] y = Column<double>("ar2.csv", 1);
double[] orders = Arange(8).Map(i => i + 1);
double[] left = orders.Map(p => SeriesStatistics.LevinsonDurbin<double>(SeriesStatistics.Autocovariance<double>(y, (int)p), (int)p).InnovationVariance);
NewFigure(9, 4.2); Plot(orders, left, Blue, 2, "o-"); XLabel("order p"); YLabel("noise variance left"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

The recursion, written generically.

```ndsharp
static (T[] Phi, T Variance) Levinson<T>(T[] g, int p) where T : IFloatingPointIeee754<T>
{
    var phi = new T[p];
    T v = g[0];
    for (int k = 1; k <= p; k++)
    {
        T top = g[k];
        for (int j = 1; j < k; j++) top -= phi[j - 1] * g[k - j];
        T kappa = top / v;
        var previous = (T[])phi.Clone();
        phi[k - 1] = kappa;
        for (int j = 1; j < k; j++) phi[j - 1] = previous[j - 1] - kappa * previous[k - j - 1];
        v *= T.One - kappa * kappa;
        Console.WriteLine($"{typeof(T).Name,-9} order {k}: kappa = {double.CreateChecked(kappa),6:0.000}  variance {double.CreateChecked(v):0.000}");
    }
    return (phi, v);
}
var mine = Levinson(SeriesStatistics.Autocovariance<double>(y, 4), 4);
var dec = Levinson(SeriesStatistics.Autocovariance<Decimal64>(Column<Decimal64>("ar2.csv", 1), 2), 2);
```

```text
Double    order 1: kappa =  0.787  variance 1.381
Double    order 2: kappa = -0.440  variance 1.113
Double    order 3: kappa =  0.015  variance 1.113
Double    order 4: kappa = -0.028  variance 1.112
Decimal64 order 1: kappa =  0.787  variance 1.381
Decimal64 order 2: kappa = -0.440  variance 1.113
```

## Check

The recursion and the direct solution of (1) must agree.

```ndsharp
double[] g = SeriesStatistics.Autocovariance<double>(y, 4);
var matrix = MathemaSharp.Arrays.NDArray<double>.Zeros(4, 4);
for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) matrix[i, j] = g[Math.Abs(i - j)];
double[] direct = MathemaSharp.LinearAlgebra.MatrixAlgebra.LeastSquares<double>(matrix, g[1..5]);
Check(direct.Zip(mine.Phi).All(p => Math.Abs(p.First - p.Second) < 1e-9), "same coefficients");
Console.WriteLine("checked");
```

```text
checked
```

### Answer

Yes. The equations turn the autocorrelations into coefficients. The partial values are 0.787, $-0.440$, then about zero, and the noise variance stops falling at 1.11 after order 2.

## Limits

Yule-Walker is quick and safe but not the most accurate estimate when the roots are close to the unit circle; maximum likelihood does better (7.6).

## Exercises

1. For AR(1), what is $\varphi_1$?
2. If $\kappa_k = 0$, what does the order $k$ model look like?

### Solutions

1. $r_1$.
2. Like the order $k-1$ model: nothing is added.

## Summary

- Autocorrelations determine the AR coefficients.
- Levinson-Durbin solves the equations order by order.
