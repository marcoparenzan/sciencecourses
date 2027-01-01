# 10.5 Quantiles and the pinball loss

**Question.** A forecast says "9 times in 10, fewer than 4 spare parts". How is such a claim scored?

**You need:** 10.1, 2.4. **You get:** how to judge a forecast of a quantile.

## The idea

A **quantile forecast** $q_p$ claims that the outcome is below it with probability $p$. The proper score is the **pinball loss**:

$$\rho_p(y, q) = \begin{cases} p\,(y-q) & y\ge q\\ (1-p)\,(q-y) & y<q\end{cases} \tag{1}$$

With $p=0.9$, being below the outcome costs nine times as much as being above. Its average is smallest when $q$ is the true $p$-quantile: a forecaster cannot gain by lying. With $p=0.5$ it is half the absolute error.

## The picture

**Simulated** daily sales of a spare part: small counts, many zeros. And the average loss of each constant forecast for $p=0.9$.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] y = Column<double>("demand.csv", 1);
double[] candidates = Arange(61).Map(i => i * 0.1);
NewFigure(9, 6);
Subplot(2, 1, 1); Bar(Arange(200), y, color: Blue, width: 0.8); Title("units per day");
Subplot(2, 1, 2); Plot(candidates, candidates.Map(q => Accuracy.PinballLoss<double>(y, Enumerable.Repeat(q, 200).ToArray(), 0.9)), Orange, 2); Title("pinball loss, p = 0.9"); XLabel("forecast q");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
static void Quantiles<T>() where T : IFloatingPointIeee754<T>
{
    T[] y = Column<T>("demand.csv", 1);
    foreach (var text in new[] { "0.5", "0.9" })
    {
        T p = T.Parse(text, CultureInfo.InvariantCulture);
        T q = SeriesStatistics.Quantile<T>(y, p);
        T loss = Accuracy.PinballLoss<T>(y, Enumerable.Repeat(q, y.Length).ToArray(), p);
        T naive = Accuracy.PinballLoss<T>(y[1..], y[..^1], p);
        Console.WriteLine($"{typeof(T).Name,-9} p = {text}: quantile {double.CreateChecked(q):0.0}, loss {double.CreateChecked(loss):0.000}; yesterday's value {double.CreateChecked(naive):0.000}");
    }
}
Quantiles<double>(); Quantiles<Decimal64>();
double mean = y.Average();
Console.WriteLine($"mean of the demand {mean:0.00}");
```

```text
Double    p = 0.5: quantile 2.0, loss 0.485; yesterday's value 0.628
Double    p = 0.9: quantile 3.0, loss 0.210; yesterday's value 0.624
Decimal64 p = 0.5: quantile 2.0, loss 0.485; yesterday's value 0.628
Decimal64 p = 0.9: quantile 3.0, loss 0.210; yesterday's value 0.624
mean of the demand 1.60
```

## Check

The quantile beats its neighbours.

```ndsharp
double Loss(double q) => Accuracy.PinballLoss<double>(y, Enumerable.Repeat(q, y.Length).ToArray(), 0.9);
double best = SeriesStatistics.Quantile<double>(y, 0.9);
Check(Loss(best) <= Loss(best - 0.5) && Loss(best) <= Loss(best + 0.5), "minimum");
Console.WriteLine($"{Loss(best - 1):0.000}  {Loss(best):0.000}  {Loss(best + 1):0.000}");
```

```text
0.325  0.210  0.255
```

### Answer

With the pinball loss. For $p=0.9$ the constant forecast 3 has loss 0.210, against 0.325 for 2 and 0.255 for 4; using yesterday\'s sales as the quantile costs 0.624. The median is 2 while the mean is 1.60.

## Limits

Quantiles of counts are steps, and many values tie for the minimum. A far quantile such as 0.999 cannot be verified on a few hundred days.

## Exercises

1. Which $p$ makes the pinball loss proportional to the absolute error?
2. Why not score quantiles with the squared error?

### Solutions

1. $p=0.5$.
2. The squared error is smallest at the mean, not at a quantile.

## Summary

- A quantile claim has a proper score.
- Asymmetric costs, asymmetric loss.
