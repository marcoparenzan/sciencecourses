# 13.4 Reading eigenvalues from the picture

**Question.** Without computing: what are the eigenvalues of a projection, a mirror, a shear and a stretch?

**You need:** 13.1, 2.3. **You get:** eigenvalues from geometry.

## The picture

```ndsharp
var cases = new (string Name, double[,] M)[] {
    ("stretch", Matrix([2, 0], [0, 0.5])), ("shear", Matrix([1, 1], [0, 1])),
    ("projection", Matrix([0.5, 0.5], [0.5, 0.5])), ("mirror", Matrix([0, 1], [1, 0])) };
var t = Linspace(0, 2 * PI, 121);
NewFigure(8, 8);
for (int k = 0; k < 4; k++)
{
    Subplot(2, 2, k + 1);
    var image = t.Map(a => Multiply(cases[k].M, new[] { Cos(a), Sin(a) }));
    Plot(t.Map(Cos), t.Map(Sin), Gray);
    Plot(image.Map(p => p[0]), image.Map(p => p[1]), Blue, 2);
    var (w, v) = Eig(cases[k].M);
    for (int j = 0; j < 2; j++) Arrow(w[j].Real * v[0, j].Real, w[j].Real * v[1, j].Real, j == 0 ? Orange : Green);
    AxisEqual(); XLim(-2.2, 2.2); YLim(-2.2, 2.2); Title(cases[k].Name);
}
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

- Stretch $\mathrm{diag}(a,b)$: $a, b$, along the axes.
- Projection, $P^2 = P$: $\lambda^2 = \lambda$, so $\lambda \in \{1, 0\}$ (kept and flattened).
- Mirror, $H^2 = I$: $\lambda \in \{1, -1\}$ (in the mirror and across it).
- Shear: only $\lambda = 1$, with **one** direction.

## Compute

```ndsharp
foreach (var (name, M) in cases) Console.WriteLine($"{name,-10} {Cx(Eig(M).Values)}");
```

```text
stretch    [2  0.5]
shear      [1  1]
projection [1  0]
mirror     [1  -1]
```

## Check

```ndsharp
var expected = new[] { new[] { 2, 0.5 }, new[] { 1.0, 1 }, new[] { 1.0, 0 }, new[] { 1.0, -1 } };
for (int k = 0; k < 4; k++)
    Check(Eig(cases[k].M).Values.Map(z => z.Real).Map(expected[k], (a, b) => Abs(a - b)).Max() < 1e-7, cases[k].Name);
Check(MatrixRank(Subtract(cases[1].M, Identity(2))) == 1, "the shear keeps one direction only");
Console.WriteLine("all four read from the picture");
```

```text
all four read from the picture
```

### Answer

Projection: 1 and 0. Mirror: 1 and $-1$. Shear: 1 twice. Stretch: its two factors.

## Limits

The picture shows real directions only; a rotation shows none (13.5).

## Exercises

1. Eigenvalues of the projection onto a plane in space?
2. Of the mirror in that plane?

### Solutions

1. $1, 1, 0$.
2. $1, 1, -1$.

## Summary

- $P^2 = P$ forces 0 and 1; $H^2 = I$ forces $\pm1$.
