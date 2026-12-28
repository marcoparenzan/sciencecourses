# 23.10 Density matrices: what we do not know

**Question.** Is a qubit that is $0$ or $1$ with equal chance the same as one in $|+\rangle$?

**You need:** 23.4, 18.6. **You get:** mixed states.

## The picture

Pure states are on the sphere, mixtures inside.

```ndsharp
double s = Sqrt(0.5);
Complex[] zero = [1, 0], one = [0, 1], plus = [s, s];
var pure = Outer(plus, plus);
var mixed = Add(Scale(0.5, Outer(zero, zero)), Scale(0.5, Outer(one, one)));
NewFigure(7, 6);
BlochSphere();
Arrow3(Bloch(pure), Blue, label: "|+>");
Point3(Bloch(mixed), Orange, 80);
Legend("upper left"); Title("the mixture is the centre (orange)");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

With states $\psi_k$ with probabilities $p_k$:

$$\rho = \sum_k p_k |\psi_k\rangle\langle\psi_k|, \qquad \langle A\rangle = \operatorname{tr}(\rho A) \tag{1}$$

$\rho$ is Hermitian, positive, of trace 1. $\operatorname{tr}\rho^2 = 1$ exactly for pure states.

## Compute

```ndsharp
var X = ComplexMatrix([0, 1], [1, 0]);
Console.WriteLine("pure:\n" + Show(pure) + "\nmixed:\n" + Show(mixed));
Console.WriteLine($"<X>: pure {Trace(Multiply(pure, X)).Real:0.##}, mixed {Trace(Multiply(mixed, X)).Real:0.##}");
Console.WriteLine($"purity: pure {Trace(Multiply(pure, pure)).Real:0.##}, mixed {Trace(Multiply(mixed, mixed)).Real:0.##}");
```

```text
pure:
[ 0.5  0.5 ]
[ 0.5  0.5 ]
mixed:
[ 0.5    0 ]
[   0  0.5 ]
<X>: pure 1, mixed 0
purity: pure 1, mixed 0.5
```

## Check

```ndsharp
Check(Abs(Trace(Multiply(pure, X)).Real - 1) < 1e-12 && Trace(Multiply(mixed, X)).Magnitude < 1e-12, "X tells them apart");
Check(Abs(Trace(mixed).Real - 1) < 1e-12 && Abs(Trace(Multiply(mixed, mixed)).Real - 0.5) < 1e-12, "trace 1, purity 1/2");
Console.WriteLine("superposition is not ignorance");
```

```text
superposition is not ignorance
```

### Answer

No. Both give 0 and 1 equally, but measuring $X$ is certain for $|+\rangle$ and random for the mixture.

## Limits

Different mixtures can have the same $\rho$ and are then indistinguishable.

## Exercises

1. $\rho$ for equal mixture of $|+\rangle$ and $|-\rangle$?
2. Bloch point of $\mathrm{diag}(0.8, 0.2)$?

### Solutions

1. $I/2$, the same as above.
2. $(0, 0, 0.6)$.

## Summary

- $\rho$ holds everything measurements can tell.
