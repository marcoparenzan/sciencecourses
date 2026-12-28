# 15.7 Phase portraits: nodes, saddles, spirals, centres

**Question.** What kind of motion is $x' = \begin{bmatrix}-0.5&-2\\2&-0.5\end{bmatrix}x$?

**You need:** 15.6, 13.6. **You get:** the four kinds of equilibrium.

## The picture

```ndsharp
var kinds = new (string Name, double[,] A)[] {
    ("node", Matrix([-1, 0], [0, -2])), ("saddle", Matrix([1, 0], [0, -1])),
    ("spiral", Matrix([-0.5, -2], [2, -0.5])), ("centre", Matrix([0, -1], [1, 0])) };
NewFigure(8, 8);
for (int k = 0; k < 4; k++)
{
    Subplot(2, 2, k + 1);
    var step = Expm(Scale(0.05, kinds[k].A));
    foreach (var a in Linspace(0, 2 * PI, 9)[..8])
    {
        double[] x = [1.8 * Cos(a + 0.1), 1.8 * Sin(a + 0.1)];
        var path = new List<double[]> { x };
        for (int i = 0; i < 80 && Norm(x) < 4; i++) path.Add(x = Multiply(step, x));
        Plot(path.Select(p => p[0]).ToArray(), path.Select(p => p[1]).ToArray(), Blue, 1);
    }
    AxisEqual(); XLim(-2.5, 2.5); YLim(-2.5, 2.5); Title(kinds[k].Name);
}
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

The eigenvalues decide:

| Eigenvalues | Portrait |
|---|---|
| real, same sign | node |
| real, opposite signs | saddle |
| $a \pm bi$, $a \ne 0$ | spiral |
| $\pm bi$ | centre |

Stable exactly when every $\operatorname{Re}\lambda < 0$, since $|e^{\lambda t}| = e^{t\,\mathrm{Re}\lambda}$.

## Compute

```ndsharp
foreach (var (name, A) in kinds) Console.WriteLine($"{name,-7} {Cx(Eig(A).Values)}");
```

```text
node    [-1  -2]
saddle  [1  -1]
spiral  [-0.5+2i  -0.5-2i]
centre  [i  -i]
```

## Check

```ndsharp
var w = Eig(kinds[2].A).Values;
Check(Abs(w[0].Real + 0.5) < 1e-9 && Abs(w[0].Imaginary - 2) < 1e-9, "-0.5 +/- 2i");
Console.WriteLine("inward spiral");
```

```text
inward spiral
```

### Answer

A stable spiral: it turns at rate 2 and shrinks as $e^{-t/2}$.

## Limits

Repeated and zero eigenvalues give borderline pictures not in the table.

## Exercises

1. Which of the four is unstable here?
2. In terms of the trace, when is a $2\times2$ system with positive determinant stable?

### Solutions

1. The saddle.
2. When the trace is negative.

## Summary

- Real part: grow or decay. Imaginary part: turn.
