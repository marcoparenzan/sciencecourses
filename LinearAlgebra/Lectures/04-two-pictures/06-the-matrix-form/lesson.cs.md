# 4.6 The matrix form Ax = b

**Question.** A café knows the totals of three orders. What does each item cost?

**You need:** 3.2, 4.2. **You get:** how to turn a problem into $Ax = b$, and what each part means.

## The picture

| Order | coffee | croissant | juice | total |
|---|---|---|---|---|
| 1 | 2 | 1 | 0 | 3.90 |
| 2 | 1 | 2 | 1 | 6.70 |
| 3 | 0 | 1 | 2 | 6.50 |

```ndsharp
double[,] A = Matrix([2, 1, 0], [1, 2, 1], [0, 1, 2]);
double[] b = [3.90, 6.70, 6.50];

NewFigure(7, 6);
Space(3, 20, -50);
Arrow3(Column(A, 0), Blue, label: "coffee");
Arrow3(Column(A, 1), Orange, label: "croissant");
Arrow3(Column(A, 2), Green, label: "juice");
Legend("upper left"); Title("each item is an arrow: how much of it in each order");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$A x = b \tag{1}$$

| Part | Here |
|---|---|
| $A$, $m \times n$ | what each order contains: $m$ equations |
| $x$, $n$ numbers | the unknown prices |
| $b$, $m$ numbers | the totals |

A row of (1) is one order. A column of $A$ is one item across all orders.

## Compute

```ndsharp
double[] x = Solve(A, b);
Console.WriteLine($"coffee {x[0]:0.00}, croissant {x[1]:0.00}, juice {x[2]:0.00}");
```

```text
coffee 1.20, croissant 1.50, juice 2.50
```

## Check

Recompute the bills, and price an order that was not used:

```ndsharp
Console.WriteLine("bills: " + Show(Multiply(A, x), "0.00"));
Console.WriteLine($"one of each: {Dot([1, 1, 1], x):0.00}");
Check(Norm(Multiply(A, x).Map(b, (p, q) => p - q)) < 1e-12, "bills agree");
Check(Norm(x.Map(new double[] { 1.20, 1.50, 2.50 }, (p, q) => p - q)) < 1e-12, "the prices of the answer");
```

```text
bills: [3.90 6.70 6.50]
one of each: 5.20
```

### Answer

Coffee 1.20, croissant 1.50, juice 2.50.

## Limits

Real data carry errors, and there are usually more orders than items; then there is no exact solution and we look for the closest one (10.6).

## Exercises

1. What happens if order 3 is order 1 plus order 2?
2. How many orders are needed at least for three prices?

### Solutions

1. It adds no information: the matrix is singular.
2. Three, and independent ones.

## Summary

- Unknowns in $x$, what multiplies them in $A$, results in $b$.
- Rows are equations, columns are the contribution of each unknown.
