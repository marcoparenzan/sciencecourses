# 4.3 Choosing alpha

**Question.** Which $\alpha$ should we use, and how much does it matter?

**You need:** 4.2, 2.7. **You get:** estimation by one-step errors.

## The idea

Choose the $\alpha$ that would have forecast best **one step ahead** on the past:

$$\hat\alpha = \arg\min_\alpha \sum_{t=2}^{n} \left(y_t - \ell_{t-1}(\alpha)\right)^2 \tag{1}$$

There is no formula: the sum is searched numerically. For one parameter the **golden section** search shrinks the interval by 0.618 at each step and needs only comparisons, so it works in any number type.

Each error in (1) uses only the past of its instant, so the criterion is not leaking. The chosen $\alpha$ itself, however, has seen the whole training set: judge the result on a later test set.

For this simulated series there is a theoretical answer too: the level drifts with variance $q=1$ and is seen with noise variance $r=9$, and lesson 6.4 shows that the best $\alpha$ depends on $q/r$ alone.

## The picture

The one-step error as a function of $\alpha$.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] y = Column<double>("level.csv", 1);
double[] alphas = Arange(99).Map(i => (i + 1) / 100);
double[] rmse = alphas.Map(a => Math.Sqrt(ExponentialSmoothing.Ses<double>(y, a, 0).Sse / (y.Length - 1)));
NewFigure(9, 4.2); Plot(alphas, rmse, Blue, 2); XLabel("alpha"); YLabel("one-step RMSE"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
static void Fit<T>() where T : IFloatingPointIeee754<T>
{
    T[] v = Column<T>("level.csv", 1);
    T a = ExponentialSmoothing.FitSesAlpha<T>(v);
    Console.WriteLine($"{typeof(T).Name,-9} alpha = {double.CreateChecked(a):0.0000}");
}
Fit<float>(); Fit<double>(); Fit<Decimal64>();
double best = ExponentialSmoothing.FitSesAlpha<double>(y);
double train = ExponentialSmoothing.FitSesAlpha<double>(y[..200]);
Func<double, double> later = a => Math.Sqrt(Enumerable.Range(200, 100).Average(t => Math.Pow(y[t] - ExponentialSmoothing.Ses<double>(y[..t], a, 1).Forecast[0], 2)));
Console.WriteLine($"chosen on the first 200: {train:0.000}; RMSE on the last 100: {later(train):0.000}, with alpha 0.8: {later(0.8):0.000}");
```

```text
Single    alpha = 0.2872
Double    alpha = 0.2877
Decimal64 alpha = 0.2877
chosen on the first 200: 0.335; RMSE on the last 100: 3.877, with alpha 0.8: 4.283
```

## Check

The theoretical value for $q/r = 1/9$: $P = (q+\sqrt{q^2+4qr})/2$, $\alpha = P/(P+r)$.

```ndsharp
double theory = KalmanFilter.LocalLevelSteadyStateGain<double>(1, 9);
Console.WriteLine($"theory {theory:0.000}, estimated {best:0.000}");
Check(Abs(theory - best) < 0.1, "close to theory");
```

```text
theory 0.282, estimated 0.288
```

### Answer

The one with the smallest one-step error: 0.288, next to the theoretical 0.282. Chosen on the first 200 values (0.335) it still gives RMSE 3.88 on the last 100, against 4.28 for a careless 0.8.

## Limits

The curve is flat near its minimum: very different values forecast almost equally well. An estimate near 0 or 1 is a hint that this is the wrong model.

## Exercises

1. Why not choose $\alpha$ by the errors on the test set?
2. What does $\hat\alpha\approx1$ say about the series?

### Solutions

1. The test would then have been used to choose, and its score would be optimistic (2.8).
2. The series behaves like a random walk: the last value is the best level.

## Summary

- Estimate $\alpha$ from one-step errors.
- Flat minima: the exact value matters little.
