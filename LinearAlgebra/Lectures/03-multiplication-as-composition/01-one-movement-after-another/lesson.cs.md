# 3.1 One movement after another

**Question.** We shear the plane with $S$ and then turn it by $90°$ with $R$. Is there a single matrix that does both at once?

**You need:** 2.4, 2.5. **You get:** the meaning of the product of two matrices.

## The picture

```ndsharp
double[,] S = Matrix([1, 1], [0, 1]);
double[,] R = Matrix([0, -1], [1, 0]);

void Panel(int k, double[,] M, string title)
{
    Subplot(1, 3, k);
    TransformedGrid(M, extent: 2);
    Arrow(Column(M, 0), Blue); Arrow(Column(M, 1), Orange);
    AxisEqual(); XLim(-4.5, 4.5); YLim(-4.5, 4.5); Title(title);
}
NewFigure(12, 4);
Panel(1, Identity(2), "start");
Panel(2, S, "after the shear S");
Panel(3, Multiply(R, S), "then the turn R");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

After both movements the grid is still a grid of equal parallelograms with the origin in place: the result is linear, so it is a matrix.

## Equations

A vector is first moved by $S$, then what comes out is moved by $R$:

$$v \mapsto Sv \mapsto R(Sv) \tag{1}$$

The **product** $RS$ is defined as the single matrix that does the same:

$$(RS)\,v = R(Sv) \quad\text{for every } v \tag{2}$$

The one written on the right acts first.

## Compute

Its columns are where the basis arrows end after both movements:

```ndsharp
double[] first = Multiply(R, Multiply(S, [1, 0]));
double[] second = Multiply(R, Multiply(S, [0, 1]));
double[,] C = FromColumns(first, second);
Console.WriteLine("R S =\n" + Show(C));
```

```text
R S =
[ 0  -1 ]
[ 1   1 ]
```

## Check

One step or two, any vector ends in the same place:

```ndsharp
Seed(5);
for (int i = 0; i < 100; i++)
{
    var v = Randn(2);
    Check(Norm(Multiply(C, v).Map(Multiply(R, Multiply(S, v)), (a, b) => a - b)) < 1e-12, "C v = R (S v)");
}
Console.WriteLine(Show(Multiply(R, S)));
```

```text
[ 0  -1 ]
[ 1   1 ]
```

### Answer

Yes: $RS = \begin{bmatrix}0&-1\\1&1\end{bmatrix}$.

## Limits

The sizes must fit: what comes out of the first map must be something the second accepts. An $m\times n$ times an $n \times p$ is $m \times p$.

## Exercises

1. What is the product of two rotations by $30°$ and $60°$?
2. What is $P P$ for the projection of 2.6?

### Solutions

1. The rotation by $90°$.
2. $P$ itself.

## Summary

- A product of matrices is a composition of movements.
- $AB$: first $B$, then $A$.
- Its columns are where the basis arrows finish.
