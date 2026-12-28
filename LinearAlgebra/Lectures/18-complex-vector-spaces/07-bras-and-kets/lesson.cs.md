# 18.7 Bras, kets and outer products

**Question.** What are $\langle\phi|\psi\rangle$ and $|\psi\rangle\langle\phi|$?

**You need:** 18.6. **You get:** the notation of quantum mechanics.

## The picture

The number $\langle\phi|\psi\rangle$ is a point of the complex plane, inside the unit circle for unit vectors.

```ndsharp
var I = Complex.ImaginaryOne;
double s = Sqrt(0.5);
Complex[] psi = [s, I * s], phi = [1, 0], chi = [s, s];
NewFigure(6, 6);
Circle();
Arrow(Inner(phi, psi), Blue, "<phi|psi>"); Arrow(Inner(chi, psi), Orange, "<chi|psi>");
AxisEqual(); XLim(-0.2, 1.2); YLim(-0.2, 1.2); Grid(); Legend("upper right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

| Symbol | Object |
|---|---|
| $\lvert\psi\rangle$ | a column vector |
| $\langle\phi\rvert$ | its adjoint, a row |
| $\langle\phi\vert\psi\rangle$ | a number |
| $\lvert\psi\rangle\langle\phi\rvert$ | a matrix of rank 1 |

$$\big(|\psi\rangle\langle\phi|\big)\,|\chi\rangle = |\psi\rangle\,\langle\phi|\chi\rangle \tag{1}$$

## Compute

```ndsharp
var M = Outer(psi, phi);
Console.WriteLine($"<phi|psi> = {Cx(Inner(phi, psi))}");
Console.WriteLine("|psi><phi| =\n" + Show(M));
```

```text
<phi|psi> = 0.7071
|psi><phi| =
[  0.7071  0 ]
[ 0.7071i  0 ]
```

## Check

```ndsharp
var left = Multiply(M, chi);
var number = Inner(phi, chi);
Check(left.Map(psi, (l, p) => (l - number * p).Magnitude).Max() < 1e-12, "associativity");
Console.WriteLine("a number and a matrix");
```

```text
a number and a matrix
```

### Answer

A number, the inner product, and a rank-one matrix.

## Limits

The notation hides the dimension: keep it in mind.

## Exercises

1. $\operatorname{tr}|\psi\rangle\langle\phi|$?
2. Adjoint of $|\psi\rangle\langle\phi|$?

### Solutions

1. $\langle\phi|\psi\rangle$.
2. $|\phi\rangle\langle\psi|$.

## Summary

- Bra-ket closes to a number; ket-bra opens to a matrix.
