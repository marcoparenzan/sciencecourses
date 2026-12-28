# 23.5 The qubit and the Bloch sphere

**Question.** Where on a sphere is $\cos\frac\theta2|0\rangle + e^{i\varphi}\sin\frac\theta2|1\rangle$?

**You need:** 23.2, 18.9. **You get:** every qubit state as a direction in space.

## The picture

```ndsharp
var I = Complex.ImaginaryOne;
double s = Sqrt(0.5);
NewFigure(7, 6);
BlochSphere(22, -20);
foreach (var (state, color, name) in new[] { (new Complex[] { 1, 0 }, Black, "|0>"), ([s, s], Blue, "|+>"), ([s, I * s], Orange, "|i>"), ([Cos(PI / 6), Sin(PI / 6)], Green, "θ = 60°") })
    Arrow3(Bloch(state), color, label: name);
Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

Up to a phase every qubit is

$$|\psi\rangle = \cos\tfrac\theta2|0\rangle + e^{i\varphi}\sin\tfrac\theta2|1\rangle \tag{1}$$

and its point is $(\sin\theta\cos\varphi, \sin\theta\sin\varphi, \cos\theta) = (\langle X\rangle, \langle Y\rangle, \langle Z\rangle)$. **Orthogonal states are opposite points**: angles on the sphere are twice those of the vectors.

## Compute

```ndsharp
double th = PI / 3, ph = PI / 4;
Complex[] psi = [Cos(th / 2), Complex.Exp(I * ph) * Sin(th / 2)];
Console.WriteLine($"point {Show(Bloch(psi), "0.####")}");
```

```text
point [0.6124 0.6124 0.5]
```

## Check

```ndsharp
var r = Bloch(psi);
Check(Abs(r[0] - Sin(th) * Cos(ph)) < 1e-12 && Abs(r[1] - Sin(th) * Sin(ph)) < 1e-12 && Abs(r[2] - Cos(th)) < 1e-12, "spherical coordinates");
Check(Abs(Norm(r) - 1) < 1e-12, "on the sphere");
Console.WriteLine("direction (theta, phi)");
```

```text
direction (theta, phi)
```

### Answer

At polar angle $\theta$ from $|0\rangle$ and azimuth $\varphi$.

## Limits

The picture exists for one qubit only; two need more than two spheres (25.3).

## Exercises

1. Points of $|1\rangle$ and $|-\rangle$?
2. Which states are on the equator?

### Solutions

1. South pole; $-x$.
2. Those with equal probabilities for 0 and 1.

## Summary

- A qubit is a direction in space.
