# 7.2 The null space: what is sent to zero

**Question.** Which vectors does the same matrix $A$ send to zero?

**You need:** 7.1. **You get:** the second subspace.

## The picture

```ndsharp
double[,] A = Matrix([1, 0, 1], [0, 1, 1], [1, 1, 2]);
double[] n = Column(NullSpace(A), 0);
NewFigure(7, 6);
Space(2, 20, -65);
Plot3([2 * n[0], -2 * n[0]], [2 * n[1], -2 * n[1]], [2 * n[2], -2 * n[2]], Black, 2.5, label: "sent to zero");
foreach (var p in new[] { new double[] { 1, 0, 0 }, [0, 1, 0] })
{
    Arrow3(p, Blue);
    Plot3([p[0] + n[0], p[0] - n[0]], [p[1] + n[1], p[1] - n[1]], [p[2] + n[2], p[2] - n[2]], Gray, 1);
}
Legend("upper left"); Title("each grey line lands on one point");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$N(A) = \{\, x : Ax = 0 \,\} \tag{1}$$

It is a subspace of $\mathbb{R}^n$, the input side. Adding one of its elements does not change the output:

$$A(x + n) = Ax \tag{2}$$

## Compute

```ndsharp
Console.WriteLine("null space:\n" + Show(NullSpace(A)));
foreach (var t in new[] { -1.0, 0, 2 })
{
    var x = new double[] { 1, 0, 0 }.Map(n, (p, q) => p + t * q);
    Console.WriteLine($"A {Show(x, "0")} = {Show(Multiply(A, x), "0")}");
}
```

```text
null space:
[ -1 ]
[ -1 ]
[  1 ]
A [2 1 -1] = [1 0 1]
A [1 0 0] = [1 0 1]
A [-1 -2 2] = [1 0 1]
```

## Check

```ndsharp
Check(Norm(Multiply(A, n)) < 1e-12, "A n = 0");
Check(n.SequenceEqual(new double[] { -1, -1, 1 }), "(-1, -1, 1)");
Console.WriteLine($"dimensions: {MatrixRank(A)} + {NullSpace(A).GetLength(1)} = 3");
```

```text
dimensions: 2 + 1 = 3
```

### Answer

The multiples of $(-1,-1,1)$: a line.

## Limits

$N(A)$ lives where $x$ lives, $C(A)$ where $b$ lives. For a non-square matrix these are spaces of different sizes.

## Exercises

1. What is $N(A)$ for an invertible $A$?
2. Is $\{x : Ax = b\}$, with $b \ne 0$, a subspace?

### Solutions

1. $\{0\}$.
2. No: it does not contain 0.

## Summary

- $N(A)$: the directions that $A$ flattens.
- Solutions of $Ax = b$ come in families that differ by elements of $N(A)$.
