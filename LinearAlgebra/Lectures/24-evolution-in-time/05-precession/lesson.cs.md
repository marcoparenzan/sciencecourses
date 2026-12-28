# 24.5 Precession on the Bloch sphere

**Question.** A spin along $x$ sits in a magnetic field along $z$. What does it do?

**You need:** 24.3, 23.5. **You get:** Larmor precession.

## The picture

```ndsharp
var I = Complex.ImaginaryOne;
var Z = ComplexMatrix([1, 0], [0, -1]);
double s = Sqrt(0.5), omega = 1;
var start = new Complex[] { s, s };                       // along x
var path = Linspace(0, 1.6 * PI, 100).Map(t => Bloch(Multiply(Expm(Scale(-I * omega * t / 2, Z)), start)));
NewFigure(7, 6);
BlochSphere();
Plot3(path.Map(p => p[0]), path.Map(p => p[1]), path.Map(p => p[2]), Blue, 2);
Arrow3(path[0], Black, label: "start"); Arrow3(path[^1], Orange, label: "later");
Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

For $H = \tfrac12\hbar\omega Z$, $U(t) = \mathrm{diag}(e^{-i\omega t/2}, e^{i\omega t/2})$, so a state at polar angle $\theta$ has

$$\langle X\rangle = \sin\theta\cos\omega t, \quad \langle Y\rangle = \sin\theta\sin\omega t, \quad \langle Z\rangle = \cos\theta \tag{1}$$

The arrow turns about the field at frequency $\omega$.

## Compute

```ndsharp
Complex[] plus = [s, s];
foreach (var t in new[] { 0.0, PI / 2, PI })
    Console.WriteLine($"t = {t:0.###}: {Show(Bloch(Multiply(Expm(Scale(-I * t / 2, Z)), plus)), "0.###")}");
```

```text
t = 0: [1 0 0]
t = 1.571: [0 1 0]
t = 3.142: [-1 0 0]
```

## Check

```ndsharp
var q = Bloch(Multiply(Expm(Scale(-I * PI / 4, Z)), plus));
Check(Abs(q[0]) < 1e-12 && Abs(q[1] - 1) < 1e-12, "a quarter turn takes x to y");
Check(path.All(p => Abs(p[2]) < 1e-9), "stays in the equatorial plane");
Console.WriteLine("precession about z");
```

```text
precession about z
```

### Answer

It turns in the equatorial plane about the field, keeping $\langle Z\rangle = 0$.

## Limits

The vector returns after $2\pi/\omega$ but the state vector returns only after $4\pi/\omega$.

## Exercises

1. A spin along $z$ in this field?
2. Frequency if the field doubles?

### Solutions

1. Nothing: it is an eigenstate.
2. Doubled.

## Summary

- A field rotates the Bloch arrow about itself.
