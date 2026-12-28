# 24.3 U(t) = e^(−iHt/ħ)

**Question.** What is $U(t)$ for $H = \tfrac12\omega Z + \tfrac12\Omega X$?

**You need:** 24.2, 15.5, 18.9. **You get:** the solution as one matrix.

## The picture

```ndsharp
var I = Complex.ImaginaryOne;
var X = ComplexMatrix([0, 1], [1, 0]); var Z = ComplexMatrix([1, 0], [0, -1]);
var H = Add(Scale(0.5, Z), Scale(0.5, X));
var path = Linspace(0, 2 * PI / Sqrt(2), 120).Map(t => Bloch(Multiply(Expm(Scale(-I * t, H)), new Complex[] { 1, 0 })));
NewFigure(7, 6);
BlochSphere(22, -40);
Plot3(path.Map(p => p[0]), path.Map(p => p[1]), path.Map(p => p[2]), Blue, 2);
double s = Sqrt(0.5);
Arrow3([s, 0, s], Orange, label: "axis of H");
Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$U(t) = e^{-iHt/\hbar} \tag{1}$$

For $H = \tfrac12\,\Omega_R\,(n\cdot\sigma)$ with a unit vector $n$, since $(n\cdot\sigma)^2 = I$:

$$U(t) = \cos\tfrac{\Omega_Rt}{2}\,I - i\sin\tfrac{\Omega_Rt}{2}\,(n\cdot\sigma) \tag{2}$$

a rotation of the Bloch sphere about $n$ by the angle $\Omega_R t$.

## Compute

```ndsharp
double time = 1.7, rabi = Sqrt(2);
var n = Scale(s, Add(X, Z));
var formula = Subtract(Scale(Cos(rabi * time / 2), ToComplex(Identity(2))), Scale(I * Sin(rabi * time / 2), n));
var U = Expm(Scale(-I * time, H));
Console.WriteLine("U =\n" + Show(U, "0.####"));
```

```text
U =
[ 0.3604-0.6596i        -0.6596i ]
[       -0.6596i  0.3604+0.6596i ]
```

## Check

```ndsharp
Check(Subtract(U, formula).Cast<Complex>().All(z => z.Magnitude < 1e-12), "formula (2)");
Check(Subtract(Multiply(Adjoint(U), U), ToComplex(Identity(2))).Cast<Complex>().All(z => z.Magnitude < 1e-12), "unitary");
Console.WriteLine("a rotation about (1,0,1)");
```

```text
a rotation about (1,0,1)
```

### Answer

Formula (2) with $n = (1,0,1)/\sqrt2$ and $\Omega_R = \sqrt{\omega^2+\Omega^2}$.

## Limits

$e^{-i(H_1+H_2)t} \ne e^{-iH_1t}e^{-iH_2t}$ when they do not commute (15.11).

## Exercises

1. $U(2\pi/\Omega_R)$?
2. $U(s)U(t)$?

### Solutions

1. $-I$: a full turn of the sphere flips the sign of the vector.
2. $U(s+t)$.

## Summary

- The Hamiltonian is the generator; its exponential is the motion.
