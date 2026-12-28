# 21.2 Kirchhoff's laws are the four subspaces

**Question.** How do the currents divide in a network with a battery?

**You need:** 21.1, 16.5. **You get:** $A^\mathsf{T}CA$.

## The picture

```ndsharp
var edges = new[] { (0, 1), (1, 2), (0, 2), (0, 3), (3, 2) };
var A = new double[5, 4];
foreach (var (e, (a, b)) in edges.Index()) { A[e, a] = -1; A[e, b] = 1; }
var C = Identity(5);                                  // unit conductances
var K = Multiply(Transpose(A), Multiply(C, A));
double[] inject = [1, 0, -1, 0];                      // 1 A in at node 1, out at node 3
var reduced = Matrix([K[0, 0], K[0, 1], K[0, 3]], [K[1, 0], K[1, 1], K[1, 3]], [K[3, 0], K[3, 1], K[3, 3]]);
var v = Solve(reduced, [1, 0, 0]);
double[] potential = [v[0], v[1], 0, v[2]];
var current = Multiply(A, potential).Map(x => -x);
NewFigure(7, 4);
Bar([1, 2, 3, 4, 5], current, color: Blue);
XLabel("edge"); Title("current in each wire");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

Potentials $x$, voltages $-Ax$, currents $y = -CAx$, and conservation $A^\mathsf{T}y = -f$:

$$A^\mathsf{T}CA\,x = f \tag{1}$$

Voltage law: voltages lie in $C(A)$. Current law: currents without sources lie in $N(A^\mathsf{T})$. One node must be grounded, because constants are in the null space.

## Compute

```ndsharp
Console.WriteLine($"potentials {Show(potential, "0.###")}");
Console.WriteLine($"currents   {Show(current, "0.###")}");
```

```text
potentials [0.5 0.25 0 0.25]
currents   [0.25 0.25 0.5 0.25 0.25]
```

## Check

```ndsharp
Check(Multiply(Transpose(A), current).Map(inject, (a, b) => Abs(a + b)).Max() < 1e-9, "current law");
Check(Abs(current[2] - 0.5) < 1e-9 && Abs(current[0] - 0.25) < 1e-9, "half direct, a quarter each side");
Console.WriteLine("conserved at every node");
```

```text
conserved at every node
```

### Answer

Half through the direct wire, a quarter through each two-wire path.

## Limits

Linear resistors only.

## Exercises

1. Is $A^\mathsf{T}CA$ invertible before grounding?
2. Total resistance between nodes 1 and 3?

### Solutions

1. No: constants.
2. $0.5\ \Omega$.

## Summary

- Networks are $A^\mathsf{T}CA$: symmetric and, once grounded, positive definite.
