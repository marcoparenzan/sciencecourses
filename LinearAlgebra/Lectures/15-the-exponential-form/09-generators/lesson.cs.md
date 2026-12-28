# 15.9 Generators of rotations: antisymmetric matrices

**Question.** Why is $e^A$ a rotation when $A^\mathsf{T} = -A$?

**You need:** 15.5, 10.2. **You get:** rotations as exponentials of velocities.

## The picture

$x' = Ax$ with $A$ antisymmetric moves every point at right angles to its position.

```ndsharp
double[,] A = Matrix([0, -3, 2], [3, 0, -1], [-2, 1, 0]);
var t = Linspace(0, 2 * PI / Sqrt(14), 90);
var path = t.Map(s => Multiply(Expm(Scale(s, A)), new double[] { 2, 0, 0 }));
NewFigure(7, 6);
Space(2.2, 25, -50);
Plot3(path.Map(p => p[0]), path.Map(p => p[1]), path.Map(p => p[2]), Blue, 2);
Arrow3(new double[] { 1, 2, 3 }.Map(v => v * 0.6), Black, label: "axis (1,2,3)");
Arrow3([2, 0, 0], Orange, label: "start");
Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$x^\mathsf{T}Ax = 0 \;\Rightarrow\; \frac{d}{dt}|x|^2 = 0 \tag{1}$$

and $(e^A)^\mathsf{T} e^A = e^{-A}e^{A} = I$, with $\det e^A = e^{\operatorname{tr}A} = 1$: a rotation.

## Compute

```ndsharp
var R = Expm(A);
Console.WriteLine("R = e^A =\n" + Show(R, "0.####"));
Console.WriteLine($"det R = {Det(R):0.####}");
Console.WriteLine($"A (1,2,3) = {Show(Multiply(A, new double[] { 1, 2, 3 }), "0.##")}");
```

```text
R = e^A =
[ -0.6949   0.7135  0.0893 ]
[  -0.192  -0.3038  0.9332 ]
[   0.693   0.6313  0.3481 ]
det R = 1
A (1,2,3) = [0 0 0]
```

## Check

```ndsharp
Check(Subtract(Multiply(Transpose(R), R), Identity(3)).Cast<double>().All(v => Abs(v) < 1e-10), "orthogonal");
Check(Abs(Det(R) - 1) < 1e-10, "no mirror");
Check(Norm(Multiply(A, new double[] { 1, 2, 3 })) == 0, "axis");
Console.WriteLine("a rotation about (1,2,3)");
```

```text
a rotation about (1,2,3)
```

### Answer

Because $e^A$ keeps lengths and has determinant 1.

## Limits

Mirrors are orthogonal but are not exponentials of real matrices: their determinant is $-1$.

## Exercises

1. Diagonal of an antisymmetric matrix?
2. How many free numbers in size 3?

### Solutions

1. Zeros.
2. Three: the angular velocity.

## Summary

- Antisymmetric matrices are rates of turning.
