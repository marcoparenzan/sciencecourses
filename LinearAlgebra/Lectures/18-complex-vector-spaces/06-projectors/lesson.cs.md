# 18.6 Projectors and the resolution of the identity

**Question.** What do the projectors of an orthonormal basis add up to?

**You need:** 18.1, 9.5. **You get:** the identity in pieces.

## The picture

```ndsharp
double[] q1 = [0.8, 0.6], q2 = [-0.6, 0.8], v = [1, 1.5];
var p1 = q1.Map(x => Dot(q1, v) * x); var p2 = q2.Map(x => Dot(q2, v) * x);
NewFigure(6, 6);
Arrow(v, Black, "v"); Arrow(p1, Blue, "P1 v"); Arrow(p2, Orange, "P2 v");
Plot([p1[0], v[0], p2[0]], [p1[1], v[1], p2[1]], Gray, style: "--");
AxisEqual(); XLim(-1, 2.2); YLim(-0.5, 2); Grid(); Legend("lower right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

For an orthonormal basis $u_k$, $P_k = u_ku_k^\dagger$ satisfies

$$P_k^2 = P_k = P_k^\dagger, \quad P_jP_k = 0\ (j \ne k), \quad \sum_k P_k = I \tag{1}$$

and for normal $A$, $A = \sum_k \lambda_k P_k$.

## Compute

```ndsharp
var I = Complex.ImaginaryOne;
double s = Sqrt(0.5);
Complex[] a = [s, I * s], b = [s, -I * s];
var Pa = Outer(a, a); var Pb = Outer(b, b);
Console.WriteLine("Pa =\n" + Show(Pa) + "\nPb =\n" + Show(Pb));
Console.WriteLine("Pa + Pb =\n" + Show(Add(Pa, Pb)));
```

```text
Pa =
[  0.5  -0.5i ]
[ 0.5i    0.5 ]
Pb =
[   0.5  0.5i ]
[ -0.5i   0.5 ]
Pa + Pb =
[ 1  0 ]
[ 0  1 ]
```

## Check

```ndsharp
bool Zero(Complex[,] M) => M.Cast<Complex>().All(z => z.Magnitude < 1e-12);
Check(Zero(Subtract(Add(Pa, Pb), ToComplex(Identity(2)))), "sum is I");
Check(Zero(Multiply(Pa, Pb)) && Zero(Subtract(Multiply(Pa, Pa), Pa)), "projectors");
Console.WriteLine("resolution of the identity");
```

```text
resolution of the identity
```

### Answer

The identity.

## Limits

For a basis that is not orthonormal the outer products do not add to $I$.

## Exercises

1. $\operatorname{tr}P_k$?
2. Is $P_1 + P_2$ a projector?

### Solutions

1. 1.
2. Yes, because $P_1P_2 = 0$.

## Summary

- $\sum u_ku_k^\dagger = I$: split, act on each piece, add.
