# 14.9 Maps that commute share eigenvectors

**Question.** If $AB = BA$ and $A$ has distinct eigenvalues, what are the eigenvectors of $B$?

**You need:** 14.1. **You get:** simultaneous diagonalisation.

## The picture

```ndsharp
double[,] A = Matrix([2, 1], [1, 2]), B = Matrix([0, 1], [1, 0]);
double s = Sqrt(0.5);
NewFigure(6, 6);
Circle();
Arrow(3 * s, 3 * s, Blue, label: "A: 3, B: 1"); Arrow(s, -s, Orange, label: "A: 1, B: -1");
AxisEqual(); XLim(-1.5, 2.8); YLim(-1.5, 2.8); Legend("upper left"); Title("one basis for both");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

If $Ax = \lambda x$ and $AB = BA$, then

$$A(Bx) = B(Ax) = \lambda (Bx) \tag{1}$$

so $Bx$ is in the eigenspace of $\lambda$. When that is a line, $Bx = \mu x$: $x$ is an eigenvector of $B$ too.

## Compute

```ndsharp
var S = FromColumns([1, 1], [1, -1]);
Console.WriteLine("S^-1 A S =\n" + Show(Multiply(Multiply(Inverse(S), A), S)));
Console.WriteLine("S^-1 B S =\n" + Show(Multiply(Multiply(Inverse(S), B), S)));
```

```text
S^-1 A S =
[ 3  0 ]
[ 0  1 ]
S^-1 B S =
[ 1   0 ]
[ 0  -1 ]
```

## Check

```ndsharp
Check(Subtract(Multiply(A, B), Multiply(B, A)).Cast<double>().All(v => v == 0), "commute");
Check(Abs(Multiply(Multiply(Inverse(S), B), S)[0, 1]) < 1e-12, "diagonal together");
Console.WriteLine("common eigenvectors");
```

```text
common eigenvectors
```

### Answer

The same ones as $A$.

## Limits

With repeated eigenvalues, one must choose the basis inside the eigenspace: $I$ commutes with everything.

## Exercises

1. Do two rotations of the plane commute?
2. Common eigenvectors of them?

### Solutions

1. Yes.
2. $(1, \mp i)$.

## Summary

- Commuting diagonalisable maps have a common eigenbasis. Quantum mechanics rests on this (23.8).
