# 3.8 The transpose and what it reverses

**Question.** Is there a way to move a matrix from one side of a dot product to the other?

**You need:** 1.5, 3.2. **You get:** the transpose and its defining property.

## The picture

```ndsharp
double[,] A = Matrix([1, 1], [0, 1]);
double[,] At = Transpose(A);

NewFigure(9, 4.5);
Subplot(1, 2, 1); TransformedGrid(A, extent: 2); Arrow(Column(A, 0), Blue); Arrow(Column(A, 1), Orange); AxisEqual(); XLim(-4.5, 4.5); YLim(-4.5, 4.5); Title("A: shear to the right");
Subplot(1, 2, 2); TransformedGrid(At, extent: 2); Arrow(Column(At, 0), Blue); Arrow(Column(At, 1), Orange); AxisEqual(); XLim(-4.5, 4.5); YLim(-4.5, 4.5); Title("transpose: shear upwards");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

The transpose is **not** the inverse: it is another movement, tied to the first through lengths and angles.

## Equations

$A^\mathsf{T}$ exchanges rows and columns: $(A^\mathsf{T})_{ij} = A_{ji}$. Its property is

$$(Ax)\cdot y = x \cdot (A^\mathsf{T}y) \tag{1}$$

and it reverses products:

$$(AB)^\mathsf{T} = B^\mathsf{T}A^\mathsf{T} \tag{2}$$

A matrix with $A^\mathsf{T} = A$ is **symmetric** (16.1).

## Compute

```ndsharp
double[] x = [2, 3], y = [-1, 4];
Console.WriteLine($"(A x).y  = {Dot(Multiply(A, x), y)}");
Console.WriteLine($"x.(At y) = {Dot(x, Multiply(At, y))}");
double[,] B = Matrix([2, 0], [1, 3]);
Console.WriteLine("(AB)t =\n" + Show(Transpose(Multiply(A, B))));
Console.WriteLine("Bt At =\n" + Show(Multiply(Transpose(B), At)));
Console.WriteLine("At A =\n" + Show(Multiply(At, A)));
```

```text
(A x).y  = 7
x.(At y) = 7
(AB)t =
[ 3  1 ]
[ 3  3 ]
Bt At =
[ 3  1 ]
[ 3  3 ]
At A =
[ 1  1 ]
[ 1  2 ]
```

## Check

```ndsharp
Seed(6);
for (int i = 0; i < 100; i++)
{
    var u = Randn(2); var v = Randn(2);
    Check(Abs(Dot(Multiply(A, u), v) - Dot(u, Multiply(At, v))) < 1e-9, "formula (1)");
}
Check(Transpose(Multiply(A, B)).Cast<double>().SequenceEqual(Multiply(Transpose(B), At).Cast<double>()), "formula (2)");
Console.WriteLine("both hold");
```

```text
both hold
```

### Answer

Yes: it arrives on the other side as the transpose.

## Limits

With complex numbers the right partner is the conjugate transpose (18.2).

## Exercises

1. Transpose a $2\times3$ matrix: what shape?
2. Why is $A^\mathsf{T}A$ always symmetric?

### Solutions

1. $3 \times 2$.
2. $(A^\mathsf{T}A)^\mathsf{T} = A^\mathsf{T}A$ by (2).

## Summary

- Rows become columns.
- It moves a matrix across a dot product.
- It reverses the order of a product, like the inverse.
