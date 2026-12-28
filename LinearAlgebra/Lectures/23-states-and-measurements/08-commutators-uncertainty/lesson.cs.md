# 23.8 Commutators and uncertainty

**Question.** Can a qubit have definite values of both $X$ and $Z$?

**You need:** 23.7, 14.9. **You get:** the uncertainty relation.

## The picture

```ndsharp
var th = Linspace(0, 360, 361);
var dz = th.Map(d => Abs(Sin(Radians(d))));
var dx = th.Map(d => Abs(Cos(Radians(d))));
NewFigure(8, 4.5);
Plot(th, dz, Blue, 2, label: "ΔZ"); Plot(th, dx, Orange, 2, label: "ΔX");
Plot(th, dz.Map(dx, (a, b) => a * a + b * b), Black, style: "--", label: "ΔZ² + ΔX²");
XLabel("θ, degrees"); YLim(0, 1.4); Legend("upper right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

With $[A,B] = AB - BA$, for every state

$$\Delta A\,\Delta B \ge \tfrac12\,|\langle[A,B]\rangle| \tag{1}$$

It is Cauchy-Schwarz. Commuting observables share eigenvectors (14.9) and can both be definite. Here $[X, Z] = -2iY$.

## Compute

```ndsharp
var I = Complex.ImaginaryOne;
var X = ComplexMatrix([0, 1], [1, 0]); var Y = ComplexMatrix([0, -I], [I, 0]); var Z = ComplexMatrix([1, 0], [0, -1]);
var C = Subtract(Multiply(X, Z), Multiply(Z, X));
Console.WriteLine("XZ - ZX =\n" + Show(C));
double Mean(Complex[,] A, Complex[] v) => Inner(v, Multiply(A, v)).Real;
double Delta(Complex[,] A, Complex[] v) => Sqrt(Max(0, Mean(Multiply(A, A), v) - Pow(Mean(A, v), 2)));
```

```text
XZ - ZX =
[ 0  -2 ]
[ 2   0 ]
```

## Check

```ndsharp
Check(Subtract(C, Scale(-2 * I, Y)).Cast<Complex>().All(z => z.Magnitude < 1e-12), "[X,Z] = -2iY");
Seed(12);
for (int k = 0; k < 500; k++)
{
    Complex[] v = [new(Randn(), Randn()), new(Randn(), Randn())];
    double n = Norm(v); v = v.Map(z => z / n);
    Check(Delta(X, v) * Delta(Z, v) >= Abs(Mean(Y, v)) - 1e-9, "uncertainty");
}
Console.WriteLine("500 random states obey the bound");
```

```text
500 random states obey the bound
```

### Answer

No: $X$ and $Z$ do not commute and share no eigenvector.

## Limits

The bound can be zero for particular states while the two observables still cannot both be definite.

## Exercises

1. A state with $\Delta X = 0$?
2. Do $Z$ and $Z^2$ commute?

### Solutions

1. $|+\rangle$.
2. Yes.

## Summary

- Uncertainty is non-commutation.
