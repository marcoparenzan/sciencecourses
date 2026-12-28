# 25.7 Quantum gates as matrices

**Question.** Is there a gate which, applied twice, is NOT?

**You need:** 25.2, 24.7. **You get:** circuits as matrix products.

## The picture

```ndsharp
var I = Complex.ImaginaryOne;
var root = ComplexMatrix([0.5 + 0.5 * I, 0.5 - 0.5 * I], [0.5 - 0.5 * I, 0.5 + 0.5 * I]);
NewFigure(7, 6);
BlochSphere();
var path = Linspace(0, PI, 60).Map(t => Bloch(Multiply(Expm(Scale(-I * t / 2, ComplexMatrix([0, 1], [1, 0]))), new Complex[] { 1, 0 })));
Plot3(path.Map(p => p[0]), path.Map(p => p[1]), path.Map(p => p[2]), Blue, 2);
Arrow3([0, 0, 1], Black, label: "start"); Arrow3(Bloch(Multiply(root, new Complex[] { 1, 0 })), Orange, label: "after one √X");
Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

| Gate | Matrix | On the sphere |
|---|---|---|
| $X$ | $\begin{bmatrix}0&1\\1&0\end{bmatrix}$ | half turn about $x$ |
| $H$ | $\tfrac1{\sqrt2}\begin{bmatrix}1&1\\1&-1\end{bmatrix}$ | swaps $x$ and $z$ |
| $T$ | $\mathrm{diag}(1, e^{i\pi/4})$ | $45^\circ$ about $z$ |
| CNOT | flips the target if the control is 1 | (two qubits) |

$H$, $T$ and CNOT approximate every unitary.

## Compute

```ndsharp
Console.WriteLine("√X =\n" + Show(root));
Console.WriteLine("√X √X =\n" + Show(Multiply(root, root)));
```

```text
√X =
[ 0.5+0.5i  0.5-0.5i ]
[ 0.5-0.5i  0.5+0.5i ]
√X √X =
[ 0  1 ]
[ 1  0 ]
```

## Check

```ndsharp
Check(Subtract(Multiply(root, root), ComplexMatrix([0, 1], [1, 0])).Cast<Complex>().All(z => z.Magnitude < 1e-12), "X");
Check(Subtract(Multiply(Adjoint(root), root), ToComplex(Identity(2))).Cast<Complex>().All(z => z.Magnitude < 1e-12), "unitary");
Console.WriteLine("square root of NOT");
```

```text
square root of NOT
```

### Answer

Yes, $\sqrt X$: a quarter turn of the sphere. No classical gate does that.

## Limits

Real gates are noisy; long circuits need error correction.

## Exercises

1. $HZH$?
2. $T^2$?

### Solutions

1. $X$.
2. $\mathrm{diag}(1, i)$, the phase gate $S$.

## Summary

- A circuit is a product of unitaries.
