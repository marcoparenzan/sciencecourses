# 18.4 Unitary matrices

**Question.** Which complex matrices keep all lengths?

**You need:** 18.2, 10.2. **You get:** the complex rotations.

## The picture

The eigenvalues of a unitary matrix lie on the unit circle.

```ndsharp
var I = Complex.ImaginaryOne;
double s = Sqrt(0.5);
var U = ComplexMatrix([s, I * s], [I * s, s]);
var w = Eig(U).Values;
NewFigure(6, 6);
Circle();
foreach (var z in w) Arrow(z, Blue);
AxisEqual(); XLim(-1.3, 1.3); YLim(-1.3, 1.3); Grid(); Title("eigenvalues");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$U$ is **unitary** when $U^\dagger U = I$. Then $\langle Uu, Uv\rangle = \langle u, v\rangle$, and each eigenvalue has $|\lambda| = 1$. Every unitary is $e^{iH}$ with $H$ Hermitian.

## Compute

```ndsharp
Console.WriteLine("U† U =\n" + Show(Multiply(Adjoint(U), U)));
Console.WriteLine($"eigenvalues {Cx(w)}");
Complex[] v = [3, 4 * I];
Console.WriteLine($"|v| = {Norm(v)}, |U v| = {Norm(Multiply(U, v)):0.####}");
```

```text
U† U =
[ 1  0 ]
[ 0  1 ]
eigenvalues [0.7071+0.7071i  0.7071-0.7071i]
|v| = 5, |U v| = 5
```

## Check

```ndsharp
var H = ComplexMatrix([0, PI / 4], [PI / 4, 0]);
Check(Subtract(Expm(Scale(I, H)), U).Cast<Complex>().All(z => z.Magnitude < 1e-9), "U = e^(iH)");
Check(w.All(z => Abs(z.Magnitude - 1) < 1e-9) && Abs(Norm(Multiply(U, v)) - 5) < 1e-9, "lengths kept");
Console.WriteLine("unitary");
```

```text
unitary
```

### Answer

The unitary ones: $U^\dagger U = I$.

## Limits

Lengths are kept in the chosen inner product only.

## Exercises

1. Is a real orthogonal matrix unitary?
2. $|\det U|$?

### Solutions

1. Yes.
2. 1.

## Summary

- Unitary = length-preserving = exponential of $i$ times Hermitian.
