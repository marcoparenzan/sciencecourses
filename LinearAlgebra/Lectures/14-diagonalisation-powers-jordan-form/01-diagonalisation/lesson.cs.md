# 14.1 A = SΛS⁻¹: change to the eigenvector basis

**Question.** In which basis is $\begin{bmatrix}4&1\\2&3\end{bmatrix}$ just a stretch?

**You need:** 13.2, 8.6. **You get:** diagonalisation.

## The picture

```ndsharp
double[,] A = Matrix([4, 1], [2, 3]), S = Matrix([1, -1], [1, 2]);
NewFigure(10, 5);
Subplot(1, 2, 1); TransformedGrid(S, 3, Gray); TransformedGrid(Multiply(A, S), 1, Blue); AxisEqual(); XLim(-8, 8); YLim(-8, 8); Title("standard basis view");
Subplot(1, 2, 2); TransformedGrid(Identity(2), 3, Gray); TransformedGrid(Matrix([5, 0], [0, 2]), 1, Blue); AxisEqual(); XLim(-8, 8); YLim(-8, 8); Title("eigenvector coordinates");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

Put independent eigenvectors in the columns of $S$. Then $AS = S\Lambda$, so

$$A = S\Lambda S^{-1}, \qquad \Lambda = \mathrm{diag}(\lambda_1, \dots, \lambda_n) \tag{1}$$

Read right to left: find the eigen-coordinates, stretch each, come back.

## Compute

```ndsharp
var L = Multiply(Multiply(Inverse(S), A), S);
Console.WriteLine("S^-1 A S =\n" + Show(L));
```

```text
S^-1 A S =
[ 5  0 ]
[ 0  2 ]
```

## Check

```ndsharp
Check(Subtract(L, Matrix([5, 0], [0, 2])).Cast<double>().All(v => Abs(v) < 1e-12), "diagonal");
Console.WriteLine("diagonal in the eigenvector basis");
```

```text
diagonal in the eigenvector basis
```

### Answer

In the basis $(1,1)$, $(-1,2)$: stretches by 5 and 2.

## Limits

It needs $n$ independent eigenvectors. Distinct eigenvalues guarantee them; repeated ones may not.

## Exercises

1. Is $S$ unique?
2. $\det A$ from (1)?

### Solutions

1. No: columns can be rescaled or reordered (with $\Lambda$).
2. $\prod \lambda_k$.

## Summary

- Diagonal means: the right basis.
