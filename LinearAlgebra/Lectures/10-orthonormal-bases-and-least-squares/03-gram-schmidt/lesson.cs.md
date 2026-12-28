# 10.3 Gram-Schmidt

**Question.** Turn $(1,1,0)$, $(1,0,1)$, $(0,1,1)$ into three orthonormal vectors spanning the same spaces, one at a time.

**You need:** 9.3, 10.1. **You get:** the construction of orthonormal bases.

## The picture

```ndsharp
double[] a = [1, 1, 0], b = [1, 0, 1], c = [0, 1, 1];
double[] Unit(double[] v) => v.Map(x => x / Norm(v));
double[] Minus(double[] v, double[] q) => v.Map(q, (x, y) => x - Dot(q, v) * y);
var q1 = Unit(a);
var q2 = Unit(Minus(b, q1));
var q3 = Unit(Minus(Minus(c, q1), q2));

NewFigure(12, 5);
Subplot(1, 2, 1); Space(1.3, 25, -35); Arrow3(a, Blue); Arrow3(b, Orange); Arrow3(c, Green); Title("before");
Subplot(1, 2, 2); Space(1.3, 25, -35); Arrow3(q1, Blue); Arrow3(q2, Orange); Arrow3(q3, Green); Title("after");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

Keep the first direction; from each next vector remove its shadows on those already made; rescale.

$$q_1 = \frac{a}{\lVert a\rVert}, \quad B = b - (q_1\cdot b)q_1, \quad C = c - (q_1\cdot c)q_1 - (q_2\cdot c)q_2 \tag{1}$$

## Compute

```ndsharp
Console.WriteLine("q1 = " + Show(q1, "0.####"));
Console.WriteLine("q2 = " + Show(q2, "0.####"));
Console.WriteLine("q3 = " + Show(q3, "0.####"));
```

```text
q1 = [0.7071 0.7071 0]
q2 = [0.4082 -0.4082 0.8165]
q3 = [-0.5774 0.5774 0.5774]
```

## Check

```ndsharp
var Q = FromColumns(q1, q2, q3);
var QtQ = Multiply(Transpose(Q), Q);
Console.WriteLine(Show(QtQ, "0.####"));
Check(QtQ.Cast<double>().Zip(Identity(3).Cast<double>(), (p, q) => Abs(p - q)).Max() < 1e-12, "orthonormal");
Check(Abs(q1[0] - 1 / Sqrt(2)) < 1e-12 && Abs(q2[2] - 2 / Sqrt(6)) < 1e-12 && Abs(q3[0] + 1 / Sqrt(3)) < 1e-12, "the values of the answer");
```

```text
[ 1  0  0 ]
[ 0  1  0 ]
[ 0  0  1 ]
```

### Answer

$q_1 = (1,1,0)/\sqrt2$, $q_2 = (1,-1,2)/\sqrt6$, $q_3 = (-1,1,1)/\sqrt3$.

## Limits

If a vector depends on the earlier ones, its remainder is zero and cannot be rescaled. In floating point the plain method can lose orthogonality (10.5).

## Exercises

1. Does the order of the input matter?
2. Apply it to $(1,0)$, $(1,1)$.

### Solutions

1. Yes: the result changes.
2. $(1,0)$, $(0,1)$.

## Summary

- Remove the shadows, normalise.
- $q_1..q_k$ span the same space as the first $k$ inputs.
