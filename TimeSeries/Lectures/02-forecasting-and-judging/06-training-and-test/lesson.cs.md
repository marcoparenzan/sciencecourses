# 2.6 Training and test

**Question.** A more flexible model always fits the past better. Why not use the most flexible one?

**You need:** 2.4. **You get:** why the fit on the past says little about the future.

## The idea

A model has parameters chosen to make the errors small **on the data it sees**, the training set. That error is not the one that matters: we care about data not yet seen, the **test set**, which in time series is always the *later* part.

Adding parameters can only lower the training error. Beyond some point the extra freedom follows the noise, which will not repeat: the test error rises. This is **overfitting**.

A polynomial trend of degree $k$ is the clearest case:

$$\hat y_t = \beta_0 + \beta_1 s + \dots + \beta_k s^k, \qquad s = t/n \tag{1}$$

fitted by least squares. Outside the training range the high powers take over, and extrapolation goes wherever the last wiggle points.

## The picture

**Simulated** data: a gently bending rise with noise. Fit on the first 45 points, test on the last 15.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

static T[] Fit<T>(T[] y, int degree, int train) where T : IFloatingPointIeee754<T>
{
    T S(int t) => T.CreateChecked(t) / T.CreateChecked(y.Length);
    var x = MathemaSharp.Arrays.NDArray<T>.Zeros(train, degree + 1);
    for (int t = 0; t < train; t++) { T power = T.One; for (int k = 0; k <= degree; k++) { x[t, k] = power; power *= S(t); } }
    T[] beta = MathemaSharp.LinearAlgebra.MatrixAlgebra.LeastSquares<T>(x, y[..train]);
    return Enumerable.Range(0, y.Length).Select(t => beta.Reverse().Aggregate(T.Zero, (sum, b) => sum * S(t) + b)).ToArray();
}
double[] y = Column<double>("curve.csv", 1), t = Arange(60);
NewFigure(9, 4.5); Plot(t, y, Gray, 1, "o", "data", 4);
Plot(t, Fit(y, 1, 45), Green, 2, label: "degree 1"); Plot(t, Fit(y, 2, 45), Blue, 2, label: "degree 2"); Plot(t, Fit(y, 7, 45), Orange, 2, label: "degree 7");
YLim(0, 70); XLabel("t"); Legend("upper left"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
static void Score<T>(T[] y, int[] degrees) where T : IFloatingPointIeee754<T>
{
    foreach (int degree in degrees)
    {
        T[] f;
        try { f = Fit(y, degree, 45); }
        catch (ArgumentException) { Console.WriteLine($"{typeof(T).Name,-9} degree {degree}: the columns are dependent at this precision"); continue; }
        Console.WriteLine($"{typeof(T).Name,-9} degree {degree}: training RMSE {double.CreateChecked(Accuracy.Rmse<T>(y.AsSpan(0, 45), f.AsSpan(0, 45))):0.00}   " +
            $"test RMSE {double.CreateChecked(Accuracy.Rmse<T>(y.AsSpan(45), f.AsSpan(45))):0.00}");
    }
}
Score(y, [0, 1, 2, 3, 5, 7]);
Score(Column<float>("curve.csv", 1), [2, 7]);
Score(Column<Decimal128>("curve.csv", 1), [2, 7]);
```

```text
Double    degree 0: training RMSE 8.80   test RMSE 14.35
Double    degree 1: training RMSE 3.28   test RMSE 5.94
Double    degree 2: training RMSE 3.05   test RMSE 2.95
Double    degree 3: training RMSE 2.99   test RMSE 9.41
Double    degree 5: training RMSE 2.95   test RMSE 39.18
Double    degree 7: training RMSE 2.79   test RMSE 146.67
Single    degree 2: training RMSE 3.05   test RMSE 2.95
Single    degree 7: the columns are dependent at this precision
Decimal128 degree 2: training RMSE 3.05   test RMSE 2.95
Decimal128 degree 7: training RMSE 2.79   test RMSE 146.67
```

## Check

The training error can never rise when the degree does.

```ndsharp
double[] training = Enumerable.Range(0, 8).Select(k => Accuracy.Rmse<double>(y.AsSpan(0, 45), Fit(y, k, 45).AsSpan(0, 45))).ToArray();
Check(Enumerable.Range(1, 7).All(k => training[k] <= training[k - 1] + 1e-9), "training error never rises");
Console.WriteLine("checked");
```

```text
checked
```

### Answer

Because the training error only measures how well the past is reproduced. It falls from 8.80 at degree 0 to 2.79 at degree 7, while the test error is best at degree 2 (2.95) and reaches 146.67 at degree 7. In `float` the degree 7 fit cannot even be computed: at 7 digits its columns look dependent. `Decimal128` computes it, and it is just as bad: precision does not cure overfitting.

## Limits

One split is one experiment (2.7), and choosing the degree by looking at the test error spends the test set (2.8). High powers are also numerically delicate: narrow types lose digits in them first.

## Exercises

1. Why are time series never split at random into training and test?
2. With 10 times more data, would degree 7 still overfit as much?

### Solutions

1. A random split would put future points in the training set, which reality never does.
2. Less: with more points per parameter there is less room to follow the noise. Extrapolating a high power stays risky.

## Summary

- The training error rewards freedom; only unseen data judge.
- In time the test set comes after the training set.
