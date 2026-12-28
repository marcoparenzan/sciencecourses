# 18.5 Normal matrices and the spectral theorem

**Question.** Which matrices have an orthonormal basis of eigenvectors?

**You need:** 18.3, 18.4. **You get:** the general spectral theorem.

## The picture

Hermitian eigenvalues lie on the real line, unitary on the circle, normal ones anywhere.

```ndsharp
var I = Complex.ImaginaryOne;
var N = ComplexMatrix([I, -1], [1, I]);
NewFigure(6, 6);
Circle();
foreach (var z in Eig(ComplexMatrix([2, -I], [I, 2])).Values) Plot([z.Real], [z.Imaginary], Blue, style: "o", markerSize: 9);
foreach (var z in Eig(N).Values) Plot([z.Real], [z.Imaginary], Orange, style: "o", markerSize: 9);
Text(1.1, 0.15, "Hermitian: real"); Text(0.1, 2.1, "a normal one");
AxisEqual(); XLim(-1.5, 3.5); YLim(-1.5, 2.5); Grid();
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$A = U\Lambda U^\dagger \text{ with unitary } U \iff A^\dagger A = AA^\dagger \tag{1}$$

Such $A$ is **normal**: Hermitian, anti-Hermitian and unitary matrices are cases.

## Compute

```ndsharp
Console.WriteLine($"eigenvalues of N {Cx(Eig(N).Values)}");
var V = Eig(N).Vectors;
Console.WriteLine("V† V =\n" + Show(Multiply(Adjoint(V), V)));
double Gap(Complex[,] M) => Subtract(Multiply(Adjoint(M), M), Multiply(M, Adjoint(M))).Cast<Complex>().Max(z => z.Magnitude);
Console.WriteLine($"commutator of N: {Gap(N):0.##}, of a shear: {Gap(ComplexMatrix([1, 1], [0, 1])):0.##}");
```

```text
eigenvalues of N [2i  0]
V† V =
[ 1  0 ]
[ 0  1 ]
commutator of N: 0, of a shear: 1
```

## Check

```ndsharp
Check(Gap(N) < 1e-12 && Gap(ComplexMatrix([1, 1], [0, 1])) > 0.5, "normal and not");
Check(Subtract(Multiply(Adjoint(V), V), ToComplex(Identity(2))).Cast<Complex>().All(z => z.Magnitude < 1e-9), "orthonormal eigenvectors");
Console.WriteLine("normal matrices diagonalise unitarily");
```

```text
normal matrices diagonalise unitarily
```

### Answer

The normal ones, $A^\dagger A = AA^\dagger$.

## Limits

A matrix can be diagonalisable without being normal: the basis is then skew.

## Exercises

1. Is a shear normal?
2. A normal matrix with all eigenvalues real is?

### Solutions

1. No.
2. Hermitian.

## Summary

- Normal = orthonormal eigenbasis.
