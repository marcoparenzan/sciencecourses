# 25.5 Partial trace and reduced states

**Question.** What is the state of one qubit of a Bell pair?

**You need:** 25.4, 23.10. **You get:** how to forget a part.

## The picture

```ndsharp
double s = Sqrt(0.5);
NewFigure(7, 6);
BlochSphere();
foreach (var (deg, color) in new[] { (0.0, Blue), (20.0, Orange), (45.0, Black) })
{
    Complex[] psi = [Cos(Radians(deg)), 0, 0, Sin(Radians(deg))];
    Point3(Bloch(PartialTrace(Outer(psi, psi), 2, 2)), color, 80);
}
Legend("upper left"); Title("one qubit of the pair, at θ = 0, 20, 45");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$\rho_A = \operatorname{tr}_B\rho, \qquad (\rho_A)_{ij} = \sum_k \rho_{ik,jk} \tag{1}$$

It gives all averages of operators on A alone: $\operatorname{tr}(\rho_A M) = \operatorname{tr}(\rho\, M\otimes I)$.

## Compute

```ndsharp
Complex[] bell = [s, 0, 0, s];
var rhoA = PartialTrace(Outer(bell, bell), 2, 2);
Console.WriteLine("rho_A =\n" + Show(rhoA));
Console.WriteLine($"purity {Trace(Multiply(rhoA, rhoA)).Real:0.##}");
```

```text
rho_A =
[ 0.5    0 ]
[   0  0.5 ]
purity 0.5
```

## Check

```ndsharp
Check(Subtract(rhoA, Scale(0.5, ToComplex(Identity(2)))).Cast<Complex>().All(z => z.Magnitude < 1e-12), "I/2");
var Z = ComplexMatrix([1, 0], [0, -1]);
var whole = Inner(bell, Multiply(Kron(Z, ToComplex(Identity(2))), bell));
Check((whole - Trace(Multiply(rhoA, Z))).Magnitude < 1e-12, "same average");
Console.WriteLine("completely unknown alone");
```

```text
completely unknown alone
```

### Answer

$I/2$, the centre of the sphere: nothing is known about it alone, although the pair is known exactly.

## Limits

The reduced states do not fix the whole: many pairs share the same $\rho_A$ and $\rho_B$.

## Exercises

1. $\rho_A$ for a product state?
2. Can an operation on B change $\rho_A$?

### Solutions

1. $|a\rangle\langle a|$, pure.
2. No, not on average.

## Summary

- A part of an entangled whole is in a mixed state.
