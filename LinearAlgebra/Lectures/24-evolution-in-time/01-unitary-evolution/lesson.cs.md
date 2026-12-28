# 24.1 Evolution preserves length: unitary matrices

**Question.** Why must the change of a closed quantum system be a rotation?

**You need:** 18.4, 23.3. **You get:** the fourth rule.

## The picture

```ndsharp
double s = Sqrt(0.5);
var U = ComplexMatrix([Cos(0.3), -Sin(0.3)], [Sin(0.3), Cos(0.3)]);
Complex[] psi = [1, 0];
NewFigure(6, 6);
Circle();
for (int k = 0; k < 8; k++) { Arrow(psi[0].Real, psi[1].Real, Blue); psi = Multiply(U, psi); }
AxisEqual(); XLim(-1.2, 1.2); YLim(-0.3, 1.2); Grid(); Title("eight steps, always on the circle");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

Probabilities must keep adding to 1, for every state, and evolution is linear:

$$|\psi'\rangle = U|\psi\rangle, \qquad U^\dagger U = I \tag{1}$$

**Rule 4.** A closed system evolves by a unitary matrix. It is reversible: $U^{-1} = U^\dagger$.

## Compute

```ndsharp
var I = Complex.ImaginaryOne;
var V = ComplexMatrix([s, I * s], [I * s, s]);
Complex[] a = [0.6, 0.8], b = [I, 0];
Console.WriteLine($"|V a| = {Norm(Multiply(V, a)):0.####}");
Console.WriteLine($"<a|b> = {Cx(Inner(a, b))}, <Va|Vb> = {Cx(Inner(Multiply(V, a), Multiply(V, b)))}");
```

```text
|V a| = 1
<a|b> = 0.6i, <Va|Vb> = 0.6i
```

## Check

```ndsharp
Check(Abs(Norm(Multiply(V, a)) - 1) < 1e-12, "length");
Check((Inner(Multiply(V, a), Multiply(V, b)) - Inner(a, b)).Magnitude < 1e-12, "angles");
Console.WriteLine("lengths and angles kept");
```

```text
lengths and angles kept
```

### Answer

Because probabilities must still add to 1, and linear maps that keep every length are unitary.

## Limits

Measurement is not unitary, and neither is a system that leaks into its surroundings.

## Exercises

1. Can two different states evolve into the same one?
2. Is a projector an allowed evolution?

### Solutions

1. No: $U$ is invertible.
2. No, unless it is $I$.

## Summary

- Closed systems rotate; nothing is lost.
