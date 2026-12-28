# 18.9 The Pauli matrices

**Question.** Can every $2\times2$ Hermitian matrix be built from four fixed ones?

**You need:** 18.3, 6.5. **You get:** the basis of the qubit.

## The picture

$H = aI + xX + yY + zZ$ has eigenvalues $a \pm |(x,y,z)|$: the traceless part is an arrow in space.

```ndsharp
NewFigure(7, 6);
Space(1.2, 25, -50);
Arrow3([1, 0, 0], Blue, label: "X"); Arrow3([0, 1, 0], Orange, label: "Y"); Arrow3([0, 0, 1], Green, label: "Z");
Arrow3([0.6, 0, 0.8], Black, label: "0.6 X + 0.8 Z");
Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$X = \begin{bmatrix}0&1\\1&0\end{bmatrix},\ Y = \begin{bmatrix}0&-i\\i&0\end{bmatrix},\ Z = \begin{bmatrix}1&0\\0&-1\end{bmatrix} \tag{1}$$

$$X^2 = Y^2 = Z^2 = I, \qquad XY = iZ = -YX \tag{2}$$

## Compute

```ndsharp
var I = Complex.ImaginaryOne;
var X = ComplexMatrix([0, 1], [1, 0]); var Y = ComplexMatrix([0, -I], [I, 0]); var Z = ComplexMatrix([1, 0], [0, -1]);
Console.WriteLine("XY =\n" + Show(Multiply(X, Y)));
var H = Add(Scale(0.6, X), Scale(0.8, Z));
Console.WriteLine($"eigenvalues of 0.6 X + 0.8 Z: {Show(EigHermitian(H).Values, "0.####")}");
```

```text
XY =
[ i   0 ]
[ 0  -i ]
eigenvalues of 0.6 X + 0.8 Z: [1 -1]
```

## Check

```ndsharp
bool Same(Complex[,] p, Complex[,] q) => Subtract(p, q).Cast<Complex>().All(z => z.Magnitude < 1e-12);
var one = ToComplex(Identity(2));
Check(Same(Multiply(X, X), one) && Same(Multiply(Y, Y), one) && Same(Multiply(Z, Z), one), "squares");
Check(Same(Multiply(X, Y), Scale(I, Z)) && Same(Multiply(Y, X), Scale(-I, Z)), "XY = iZ");
var G = ComplexMatrix([3, 1 - 2 * I], [1 + 2 * I, -1]);
var parts = new[] { one, X, Y, Z }.Map(P => Trace(Multiply(P, G)) / 2);
var rebuilt = Add(Add(Scale(parts[0], one), Scale(parts[1], X)), Add(Scale(parts[2], Y), Scale(parts[3], Z)));
Check(Same(rebuilt, G) && parts.All(c => Abs(c.Imaginary) < 1e-12), "real coefficients rebuild H");
Console.WriteLine("a basis of four");
```

```text
a basis of four
```

### Answer

Yes: $I, X, Y, Z$, with real coefficients $\tfrac12\operatorname{tr}(PH)$.

## Limits

This basis is for dimension 2; $n$ qubits use their tensor products (25.2).

## Exercises

1. Eigenvectors of $Z$?
2. $\operatorname{tr}X$, $\det X$?

### Solutions

1. $(1,0)$ and $(0,1)$.
2. 0 and $-1$.

## Summary

- A Hermitian $2\times2$ is a number plus an arrow in space.
