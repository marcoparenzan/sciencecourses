# 8.7 Several series together: VAR

**Question.** Two series influence each other. How to forecast both at once?

**You need:** 3.4, 8.5. **You get:** autoregression of a vector.

## The idea

A **vector autoregression** (Sims, 1980) makes $y_t$ a vector:

$$\mathbf y_t = \mathbf c + A_1 \mathbf y_{t-1} + \dots + A_p \mathbf y_{t-p} + \mathbf e_t \tag{1}$$

Entry $A_1[i,j]$ says how series $j$ yesterday moves series $i$ today. Each equation is an ordinary regression on the same inputs, so least squares does it, one equation at a time.

If adding the past of $x$ reduces the errors of $y$, $x$ is said to **Granger-cause** $y$: it helps to forecast, which is not the same as causing.

The price: $k$ series and $p$ lags need $k^2p$ coefficients.

## The picture

**Simulated**: $x_t = 1 + 0.6x_{t-1}+e$, $y_t = 0.5 + 0.4x_{t-1}+0.5y_{t-1}+e$.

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

double[] x = Column<double>("var2.csv", 1), y = Column<double>("var2.csv", 2);
var data = MathemaSharp.Arrays.NDArray<double>.Zeros(500, 2);
for (int t = 0; t < 500; t++) { data[t, 0] = x[t]; data[t, 1] = y[t]; }
var model = VarModel.Fit<double>(data, 1);
var future = model.Forecast(data, 15);
double[] past = Arange(60).Map(i => i + 440), ahead = Arange(15).Map(i => i + 500);
NewFigure(9, 4.5); Plot(past, x[440..], Blue, 1.2, label: "x"); Plot(past, y[440..], Orange, 1.2, label: "y");
Plot(ahead, Arange(15).Map(h => future[(int)h, 0]), Blue, 2.5, "--"); Plot(ahead, Arange(15).Map(h => future[(int)h, 1]), Orange, 2.5, "--"); Legend("upper left"); XLabel("t"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

The matrix, also in `Decimal64`.

```ndsharp
static void Matrix<T>() where T : IFloatingPointIeee754<T>
{
    T[] x = Column<T>("var2.csv", 1), y = Column<T>("var2.csv", 2);
    var data = MathemaSharp.Arrays.NDArray<T>.Zeros(500, 2);
    for (int t = 0; t < 500; t++) { data[t, 0] = x[t]; data[t, 1] = y[t]; }
    var m = VarModel.Fit<T>(data, 1);
    for (int i = 0; i < 2; i++)
        Console.WriteLine($"{typeof(T).Name,-9} c = {double.CreateChecked(m.Intercept[i]),5:0.00}   A[{i}] = {double.CreateChecked(m.Coefficients[0][i, 0]),6:0.000} {double.CreateChecked(m.Coefficients[0][i, 1]),6:0.000}");
}
Matrix<double>(); Matrix<Decimal64>();
```

```text
Double    c =  1.06   A[0] =  0.591  0.008
Double    c =  0.46   A[1] =  0.409  0.504
Decimal64 c =  1.06   A[0] =  0.591  0.008
Decimal64 c =  0.46   A[1] =  0.409  0.504
```

## Check

Granger: error variance of each series with and without the other.

```ndsharp
double Alone(double[] s) => ArimaModel.FitHannanRissanen<double>(s, 1, 0, 0).Residuals(s)[1..].Average(v => v * v);
double With(int i) => model.ResidualCovariance[i, i];
Console.WriteLine($"x: alone {Alone(x):0.000}, with y {With(0):0.000}");
Console.WriteLine($"y: alone {Alone(y):0.000}, with x {With(1):0.000}");
Check(Alone(y) / With(1) > 1.1 && Alone(x) / With(0) < 1.02, "x helps y, y does not help x");
```

```text
x: alone 1.014, with y 1.020
y: alone 1.311, with x 1.087
```

### Answer

One regression for each series on the past of both. The fit recovers $A\approx\begin{pmatrix}0.59&0.01\\0.41&0.50\end{pmatrix}$. Adding $x$ cuts the error variance of $y$ from 1.31 to about 1.08; adding $y$ does nothing for $x$.

## Limits

The series must be stationary, or cointegration has to be modelled. Coefficients multiply fast: five series with four lags already mean 100. Correlated errors make it unclear which shock moved first.

## Exercises

1. How many coefficients, intercepts included, for $k=4$, $p=2$?
2. Can $y$ Granger-cause $x$ only because both follow a third series?

### Solutions

1. $4^2\cdot2+4=36$.
2. Yes, if the third series reaches $y$ first.

## Summary

- One regression per series on the past of all.
- "Granger causes" means "helps forecast".
