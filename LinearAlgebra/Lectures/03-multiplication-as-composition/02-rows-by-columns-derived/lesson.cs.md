# 3.2 Rows by columns, derived from composition

**Question.** Where does the rule "row times column" for $AB$ come from?

**You need:** 3.1. **You get:** the rule as a consequence, not as something to memorise.

## The picture

```ndsharp
double[,] A = Matrix([2, -1], [1, 1]);
double[,] B = Matrix([1, 2], [0, 1]);
double[] b1 = Column(B, 0), b2 = Column(B, 1);

NewFigure(9, 4.5);
Subplot(1, 2, 1); TransformedGrid(B, extent: 2); Arrow(b1, Blue); Arrow(b2, Orange); AxisEqual(); XLim(-6, 6); YLim(-6, 6); Title("columns of B");
Subplot(1, 2, 2); TransformedGrid(Multiply(A, B), extent: 2); Arrow(Multiply(A, b1), Blue); Arrow(Multiply(A, b2), Orange); AxisEqual(); XLim(-6, 6); YLim(-6, 6); Title("columns of AB");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

The first movement $B$ puts the basis arrows on $b_1, b_2$. The second movement $A$ carries those two arrows on.

## Equations

Column $j$ of $AB$ is where $e_j$ ends: $B$ sends it to column $b_j$, then $A$ moves that.

$$AB = \begin{bmatrix} A b_1 & A b_2 & \cdots \end{bmatrix} \tag{1}$$

By 2.1, $A b_j$ is the combination of the columns of $A$ with the entries of $b_j$ as weights. Reading component $i$:

$$(AB)_{ij} = \sum_k A_{ik} B_{kj} \tag{2}$$

That is row $i$ of $A$ times column $j$ of $B$.

## Compute

```ndsharp
Console.WriteLine("A b1 = " + Show(Multiply(A, b1)) + ", A b2 = " + Show(Multiply(A, b2)));
var byColumns = FromColumns(Multiply(A, b1), Multiply(A, b2));
var byRule = new double[2, 2];
for (int i = 0; i < 2; i++)
    for (int j = 0; j < 2; j++)
        for (int k = 0; k < 2; k++) byRule[i, j] += A[i, k] * B[k, j];
Console.WriteLine(Show(byColumns));
Console.WriteLine(Show(byRule));
```

```text
A b1 = [2.0000 1.0000], A b2 = [3.0000 3.0000]
[ 2  3 ]
[ 1  3 ]
[ 2  3 ]
[ 1  3 ]
```

## Check

```ndsharp
Check(byColumns.Cast<double>().SequenceEqual(byRule.Cast<double>()), "the two agree");
Check(byRule.Cast<double>().SequenceEqual(Multiply(A, B).Cast<double>()), "and with the library");
Console.WriteLine("equal");
```

```text
equal
```

### Answer

From asking where the basis arrows end after two movements. Here $AB = \begin{bmatrix}2&3\\1&3\end{bmatrix}$.

## Limits

The product of two $n\times n$ matrices computed by (2) takes $n^3$ multiplications. Faster algorithms exist; real libraries gain more from reading memory in blocks (3.9).

## Exercises

1. Compute $\begin{bmatrix}1&2\\0&1\end{bmatrix}\begin{bmatrix}1&0\\3&1\end{bmatrix}$.
2. What size is a $2\times3$ times a $3 \times 4$?

### Solutions

1. $\begin{bmatrix}7&2\\3&1\end{bmatrix}$.
2. $2 \times 4$.

## Summary

- Column $j$ of $AB$ is $A$ applied to column $j$ of $B$.
- The row-by-column rule follows from that.
