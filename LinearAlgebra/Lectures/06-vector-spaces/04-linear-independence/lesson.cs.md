# 6.4 Linear independence

**Question.** Are $(1,2,3)$, $(4,5,6)$ and $(7,8,9)$ independent?

**You need:** 6.3. **You get:** the test for redundant vectors.

## The picture

```ndsharp
double[] a = [1, 2, 3], b = [4, 5, 6], c = [7, 8, 9];
NewFigure(7, 6);
Space(10, 18, -35);
Plane(1, -2, 1, 0, Gray, 0.35);
Arrow3(a, Blue, label: "a"); Arrow3(b, Orange, label: "b"); Arrow3(c, Green, label: "c");
Legend("upper left"); Title("three arrows in one plane");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

Vectors are **independent** when the only combination giving zero has all weights zero:

$$x_1 v_1 + \dots + x_k v_k = 0 \;\Rightarrow\; x_1 = \dots = x_k = 0 \tag{1}$$

That is: the null space of the matrix of columns is only $\{0\}$. Otherwise one vector is a combination of the others and adds nothing to the span.

## Compute

```ndsharp
var M = FromColumns(a, b, c);
var n = Column(NullSpace(M), 0);
Console.WriteLine($"rank {MatrixRank(M)}; weights that give zero: {Show(n, "0.##")}");
```

```text
rank 2; weights that give zero: [1 -2 1]
```

## Check

```ndsharp
var twice = b.Map(a, (p, q) => 2 * p - q);
Console.WriteLine("2b - a = " + Show(twice, "0"));
Check(twice.SequenceEqual(c), "c = 2b - a");
Check(MatrixRank(M) == 2 && Norm(Multiply(M, n)) < 1e-12, "dependent");
```

```text
2b - a = [7 8 9]
```

### Answer

No: $c = 2b - a$.

## Limits

More than $n$ vectors of $\mathbb{R}^n$ are always dependent. No two of these three are multiples of each other: dependence is a property of the whole set.

## Exercises

1. Can a set containing the zero vector be independent?
2. Are $(1,0,0)$, $(1,1,0)$, $(1,1,1)$ independent?

### Solutions

1. No.
2. Yes: the matrix is triangular with non-zero diagonal.

## Summary

- Independent: no vector is built from the others.
- Test: the null space of the columns is zero.
