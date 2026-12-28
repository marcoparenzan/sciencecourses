# 13.5 Rotations have no real eigenvectors

**Question.** Can a turn by $90^\circ$ keep any direction?

**You need:** 13.2, 12.1. **You get:** complex eigenvalues.

## The picture

```ndsharp
double[,] J = Matrix([0, -1], [1, 0]);
NewFigure(6, 6);
Circle();
foreach (var t in Linspace(0.2, 2 * PI + 0.2, 7)[..6])
{
    double[] v = [Cos(t), Sin(t)];
    Arrow(v, Blue); Arrow(Multiply(J, v), Orange);
}
AxisEqual(); XLim(-1.4, 1.4); YLim(-1.4, 1.4); Title("every arrow turns");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

For the turn by $\theta$, $\det(R - \lambda I) = \lambda^2 - 2\lambda\cos\theta + 1$, with roots

$$\lambda = \cos\theta \pm i\sin\theta \tag{1}$$

The eigenvectors are complex: for $J$, $(1, -i)$ with $i$ and $(1, i)$ with $-i$. In three dimensions a rotation has one real eigenvector: its **axis**, with $\lambda = 1$.

## Compute

```ndsharp
var (w, v) = Eig(J);
Console.WriteLine($"eigenvalues {Cx(w)}");
Console.WriteLine(Show(v));
double[,] turn3 = Matrix([0, 0, 1], [1, 0, 0], [0, 1, 0]);
Console.WriteLine($"a turn of space: {Cx(Eig(turn3).Values, "0.###")}");
```

```text
eigenvalues [i  -i]
[   0.7071   0.7071 ]
[ -0.7071i  0.7071i ]
a turn of space: [1  -0.5+0.866i  -0.5-0.866i]
```

## Check

```ndsharp
var I = Complex.ImaginaryOne;
var x = new Complex[] { 1, -I };
Check(Multiply(ToComplex(J), x).Map(x, (p, q) => (p - I * q).Magnitude).Max() < 1e-12, "J x = i x");
Check(Multiply(turn3, new double[] { 1, 1, 1 }).SequenceEqual(new double[] { 1, 1, 1 }), "axis (1,1,1)");
Console.WriteLine("no real direction in the plane; an axis in space");
```

```text
no real direction in the plane; an axis in space
```

### Answer

No real one, unless the turn is by $0^\circ$ or $180^\circ$. The eigenvalues are $\pm i$.

## Limits

A complex eigenvector is not an arrow of the plane; 13.6 says what it describes.

## Exercises

1. Eigenvalues of a turn by $180^\circ$?
2. $|\lambda|$ for any rotation?

### Solutions

1. $-1$ twice.
2. 1: lengths are kept.

## Summary

- Rotation eigenvalues are $e^{\pm i\theta}$.
- A rotation of space keeps its axis.
