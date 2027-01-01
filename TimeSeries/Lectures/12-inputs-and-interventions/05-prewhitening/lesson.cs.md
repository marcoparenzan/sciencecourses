# 12.5 Who follows whom: prewhitening

**Question.** A boiler and a room temperature: after how long, and for how long, does the room react?

**You need:** 8.5, 7.7. **You get:** the delay and shape of the effect of an input.

## The idea

With an input $x$ the output is a filtered past of it plus noise (**transfer function**):

$$y_t = c + \sum_{k\ge0} v_k\, x_{t-k} + N_t \tag{1}$$

The weights $v_k$ are the **impulse response**: the effect, $k$ steps later, of one unit of input. The cross-correlation of $x$ and $y$ (8.5) does **not** show them: the input has its own memory, which smears the picture.

**Prewhitening** (Box and Jenkins): fit an AR to $x$, and apply **that same filter** to $x$ and to $y$. The filtered input $\alpha_t$ is white, and then

$$v_k = r_{\alpha\beta}(k)\,\frac{\sigma_\beta}{\sigma_\alpha} \tag{2}$$

The first $k$ with a weight clearly different from zero is the **delay** $b$; a geometric tail says the effect is carried on.

## The picture

**Simulated** data: $y_t = 5 + \dfrac{2}{1-0.7B}x_{t-3} + N_t$.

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
NewFigure(9, 6);
Subplot(2, 1, 1); Plot(Arange(100), x[..100], Orange, 1.2); Title("boiler");
Subplot(2, 1, 2); Plot(Arange(100), y[..100], Blue, 1.2); Title("room"); XLabel("t");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

Cross-correlation before and after prewhitening.

```ndsharp
var raw = Correlation.Cross<double>(x, y, 15)[15..];
var pre = TransferFunction.Prewhiten<double>(x, y, 1, 15);
NewFigure(9, 6);
Subplot(2, 1, 1); Bar(Arange(16), raw, color: Gray, width: 0.5); Title("cross-correlation of x and y");
Subplot(2, 1, 2); Bar(Arange(16), pre.ImpulseResponse, color: Blue, width: 0.5); Title("impulse response after prewhitening"); XLabel("lag k");
ShowFigure();
Console.WriteLine("v: " + string.Join(" ", pre.ImpulseResponse.Take(9).Select(v => v.ToString("0.00"))));
```

![Figure 2](lesson.cs_images/cell-006-1.png)

```text
v: -0.08 -0.01 0.03 2.00 1.45 1.06 0.72 0.42 0.20
```

## Check

The recipe says $v_k = 0$ up to 2, then $2 \cdot 0.7^{k-3}$.

```ndsharp
static void Compare<T>() where T : IFloatingPointIeee754<T>
{
    var v = TransferFunction.Prewhiten<T>(Column<T>("heating.csv", 1), Column<T>("heating.csv", 2), 1, 8).ImpulseResponse;
    double worst = Enumerable.Range(0, 9).Max(k => Math.Abs(double.CreateChecked(v[k]) - (k < 3 ? 0 : 2 * Math.Pow(0.7, k - 3))));
    Console.WriteLine($"{typeof(T).Name,-9} largest distance from the recipe: {worst:0.00}");
    Check(worst < 0.35, "the shape of the recipe");
}
Compare<double>(); Compare<Decimal64>();
```

```text
Double    largest distance from the recipe: 0.13
Decimal64 largest distance from the recipe: 0.13
```

### Answer

The room starts to react after **3 samples** and then each effect is about 0.7 of the one before: weights 2.00, 1.45, 1.06, 0.72, against 2, 1.4, 0.98, 0.69 in the recipe. Before that the weights are near zero. The plain cross-correlation is broad and does not show where the effect starts.

## Limits

The method assumes that $x$ is not driven by $y$. A thermostat breaks this: the room controls the boiler, and the cross-correlation then mixes the two directions. Use data where the input was set from outside.

## Exercises

1. What is the long-run effect of one more unit of boiler power?
2. Why filter $y$ with the model of $x$, and not with its own?

### Solutions

1. $2 / (1 - 0.7) \approx 6.7$.
2. Only the same filter on both keeps the relation (1) between them.

## Summary

- Whiten the input, filter the output the same way.
- The cross-correlation then shows the impulse response.
