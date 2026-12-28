# 10.2 Orthogonal matrices: rigid movements

**Question.** Is $\begin{bmatrix}0.6&-0.8\\0.8&0.6\end{bmatrix}$ a rigid movement? Which one?

**You need:** 10.1, 2.4. **You get:** the matrices that keep lengths.

## The picture

```ndsharp
double[,] Q = Matrix([0.6, -0.8], [0.8, 0.6]);
NewFigure(9, 4.5);
Subplot(1, 2, 1); TransformedGrid(Identity(2), extent: 2); Arrow([1.0, 0.0], Blue); Arrow([0.0, 1.0], Orange); AxisEqual(); XLim(-3.5, 3.5); YLim(-3.5, 3.5); Title("before");
Subplot(1, 2, 2); TransformedGrid(Q, extent: 2); Arrow(Column(Q, 0), Blue); Arrow(Column(Q, 1), Orange); AxisEqual(); XLim(-3.5, 3.5); YLim(-3.5, 3.5); Title("after Q");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$Q$ square with orthonormal columns is **orthogonal**:

$$Q^\mathsf{T}Q = I, \qquad Q^{-1} = Q^\mathsf{T} \tag{1}$$

Then $(Qx)\cdot(Qy) = x\cdot y$: lengths and angles are kept. $\det Q = +1$ (a rotation) or $-1$ (it includes a mirror).

## Compute

```ndsharp
Console.WriteLine("Q^T Q =\n" + Show(Multiply(Transpose(Q), Q)));
Console.WriteLine($"det = {Det(Q):0.####}, angle = {Degrees(Atan2(Q[1, 0], Q[0, 0])):0.##} degrees");
```

```text
Q^T Q =
[ 1  0 ]
[ 0  1 ]
det = 1, angle = 53.13 degrees
```

## Check

```ndsharp
Seed(11);
for (int k = 0; k < 100; k++)
{
    var x = Randn(2); var y = Randn(2);
    Check(Abs(Dot(Multiply(Q, x), Multiply(Q, y)) - Dot(x, y)) < 1e-10, "dot products kept");
}
Check(Abs(Det(Q) - 1) < 1e-12 && Abs(Degrees(Atan2(Q[1, 0], Q[0, 0])) - 53.13) < 0.01, "a rotation by 53.13");
```

### Answer

Yes: a rotation by $53.13°$.

## Limits

A tall matrix with orthonormal columns has $Q^\mathsf{T}Q = I$ but $QQ^\mathsf{T} \neq I$: the latter is a projection.

## Exercises

1. Is a permutation matrix orthogonal?
2. Is a product of orthogonal matrices orthogonal?

### Solutions

1. Yes.
2. Yes: $(Q_1Q_2)^\mathsf{T}(Q_1Q_2) = I$.

## Summary

- Orthogonal: $Q^{-1} = Q^\mathsf{T}$.
- Rotations and reflections.
