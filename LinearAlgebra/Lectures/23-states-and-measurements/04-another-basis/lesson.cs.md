# 23.4 Measuring in another basis

**Question.** $|+\rangle$ gives random results in the $0/1$ basis. In which basis is it certain?

**You need:** 23.3, 8.3. **You get:** that randomness depends on the question asked.

## The picture

```ndsharp
double s = Sqrt(0.5);
var angle = Linspace(0, 180, 181);
double[] psi = [s, s];
NewFigure(8, 4);
Plot(angle, angle.Map(a => Pow(Dot([Cos(Radians(a)), Sin(Radians(a))], psi), 2)), Blue, 2);
XLabel("angle of the first measurement axis, degrees"); YLabel("probability of the first outcome");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

For another orthonormal basis $|u_k\rangle$:

$$p_k = |\langle u_k|\psi\rangle|^2 \tag{1}$$

a change of basis $U^\dagger\psi$, then the Born rule.

## Compute

```ndsharp
var U = ComplexMatrix([s, s], [s, -s]);
Complex[] plus = [s, s];
var coordinates = Multiply(Adjoint(U), plus);
Console.WriteLine($"in the 0/1 basis:  {Show(plus.Map(z => z.Magnitude * z.Magnitude), "0.##")}");
Console.WriteLine($"in the +/- basis:  {Show(coordinates.Map(z => z.Magnitude * z.Magnitude), "0.##")}");
```

```text
in the 0/1 basis:  [0.5 0.5]
in the +/- basis:  [1 0]
```

## Check

```ndsharp
Check(Abs(coordinates[0].Magnitude - 1) < 1e-12 && coordinates[1].Magnitude < 1e-12, "certain");
Console.WriteLine("certain in the +/- basis");
```

```text
certain in the +/- basis
```

### Answer

In the basis $|+\rangle, |-\rangle$: there it gives $+$ every time.

## Limits

No basis makes *every* state certain, and no state is certain in all bases.

## Exercises

1. Measure $|0\rangle$ in the $\pm$ basis.
2. Then measure the result in $0/1$.

### Solutions

1. Half and half.
2. Half and half: the first measurement erased the information.

## Summary

- A measurement is a choice of orthonormal basis.
