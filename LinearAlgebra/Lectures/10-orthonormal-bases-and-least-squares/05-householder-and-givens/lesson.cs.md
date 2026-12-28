# 10.5 Householder reflections and Givens rotations

**Question.** Gram-Schmidt is exact on paper. Why do libraries not use it as written?

**You need:** 9.6, 10.4. **You get:** QR by rigid movements, and a failure to remember.

## The picture

A Givens rotation turns a column until one component vanishes:

```ndsharp
double[] v = [3, 4];
double r = Norm(v);
double[,] G = Matrix([v[0] / r, v[1] / r], [-v[1] / r, v[0] / r]);
NewFigure();
Arrow(v, Blue, label: "v"); Arrow(Multiply(G, v), Orange, label: "G v");
double[] t = Linspace(0, PI / 2, 60);
Plot(t.Map(s => 5 * Cos(s)), t.Map(s => 5 * Sin(s)), Gray, 1, "--");
Grid(); AxisEqual(); XLim(-1, 6); YLim(-1, 5); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

**Givens:** a rotation in one coordinate plane zeroes one entry. **Householder:** a mirror (9.6) zeroes a whole column below the diagonal. Both are orthogonal, so errors are not magnified.

$$G = \frac1r\begin{bmatrix}a&b\\-b&a\end{bmatrix},\quad r=\sqrt{a^2+b^2}, \qquad G\begin{bmatrix}a\\b\end{bmatrix}=\begin{bmatrix}r\\0\end{bmatrix} \tag{1}$$

## Compute

Nearly parallel columns break plain Gram-Schmidt:

```ndsharp
double eps = 1e-8;
double[][] columns = [[1, eps, 0, 0], [1, 0, eps, 0], [1, 0, 0, eps]];
var q = new List<double[]>();
foreach (var a in columns)
{
    var w = a;
    foreach (var u in q) { double s = Dot(u, a); w = w.Map(u, (x, y) => x - s * y); }
    q.Add(w.Map(x => x / Norm(w)));
}
Console.WriteLine($"classical Gram-Schmidt: q2.q3 = {Dot(q[1], q[2]):0.####}");
var safe = Orth(FromColumns(columns));
Console.WriteLine($"Orth, two passes:       q2.q3 = {Dot(Column(safe, 1), Column(safe, 2)):0.##E+0}");
```

```text
classical Gram-Schmidt: q2.q3 = 0.5
Orth, two passes:       q2.q3 = 0E+0
```

## Check

```ndsharp
Console.WriteLine("G v = " + Show(Multiply(G, v), "0.####"));
Check(Norm(Multiply(G, v).Map(new double[] { 5, 0 }, (a, b) => a - b)) < 1e-12, "(5, 0)");
Check(Abs(Dot(q[1], q[2]) - 0.5) < 1e-6 && Abs(Dot(Column(safe, 1), Column(safe, 2))) < 1e-12, "lost and kept");
```

```text
G v = [5 0]
```

### Answer

In floating point it can lose orthogonality completely: here two "orthogonal" vectors make an angle of $60°$.

## Limits

Gram-Schmidt done in modified form, or twice, is good enough for many uses. Householder is the standard for dense matrices.

## Exercises

1. How many Givens rotations make a 3×3 matrix triangular?
2. Why are orthogonal steps safe?

### Solutions

1. Three.
2. They do not change lengths, so errors do not grow.

## Summary

- QR in practice: mirrors or rotations.
- Exact algebra and floating point are not the same.
