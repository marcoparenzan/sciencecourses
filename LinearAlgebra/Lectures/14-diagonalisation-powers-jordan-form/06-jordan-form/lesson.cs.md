# 14.6 Jordan form

**Question.** What is the simplest matrix of $\begin{bmatrix}5&-1\\4&1\end{bmatrix}$ in a suitable basis?

**You need:** 14.5. **You get:** chains and Jordan blocks.

## The picture

```ndsharp
double[,] A = Matrix([5, -1], [4, 1]);
double[] v = [1, 2], g = [1, 1];
NewFigure(6, 6);
Arrow(v, Blue, "v, eigenvector"); Arrow(g, Orange, "g");
Arrow(Multiply(A, g), Green, "A g = 3 g + v");
AxisEqual(); XLim(0, 5); YLim(0, 5); Grid(); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

The only eigenvalue is 3, with one eigenvector $v$. Find a second vector $g$ with

$$(A - 3I)g = v \tag{1}$$

Then $Av = 3v$, $Ag = 3g + v$: in the basis $v, g$

$$S^{-1}AS = \begin{bmatrix}3&1\\0&3\end{bmatrix} \tag{2}$$

**Every** square matrix is similar to a diagonal of such blocks, over the complex numbers.

## Compute

```ndsharp
var S = FromColumns(v, g);
var Jf = Multiply(Multiply(Inverse(S), A), S);
Console.WriteLine("S^-1 A S =\n" + Show(Jf));
```

```text
S^-1 A S =
[ 3  1 ]
[ 0  3 ]
```

## Check

```ndsharp
Check(Subtract(Jf, Matrix([3, 1], [0, 3])).Cast<double>().All(x => Abs(x) < 1e-12), "Jordan block");
Console.WriteLine("one block of size 2");
```

```text
one block of size 2
```

### Answer

$\begin{bmatrix}3&1\\0&3\end{bmatrix}$: one Jordan block, with $v = (1,2)$ and $g = (1,1)$.

## Limits

The Jordan form is for thinking, not computing: a tiny perturbation changes its blocks.

## Exercises

1. Blocks of a diagonalisable matrix?
2. Is (1) solved by one $g$ only?

### Solutions

1. All of size 1.
2. No: add any multiple of $v$.

## Summary

- Missing eigenvectors are replaced by chains: ones above the diagonal.
