# 6.5 Basis

**Question.** Is $\{(1,1), (1,-1)\}$ a basis of the plane? Is it still one with $(1,0)$ added?

**You need:** 6.3, 6.4. **You get:** sets that are just large enough.

## The picture

```ndsharp
double[,] B = Matrix([1, 1], [1, -1]);
NewFigure();
TransformedGrid(B, extent: 4, color: "#d0d0d0");
Arrow(Column(B, 0), Blue, label: "b1"); Arrow(Column(B, 1), Orange, label: "b2");
Arrow([1.0, 0.0], Gray, label: "(1, 0), redundant");
AxisEqual(); XLim(-3, 3); YLim(-3, 3); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

A **basis** is a set that is independent **and** spans the space. Then every vector has one and only one set of coordinates: two different sets would subtract to a non-trivial combination giving zero.

| | spans | independent |
|---|---|---|
| too few | no | maybe |
| basis | yes | yes |
| too many | maybe | no |

## Compute

```ndsharp
var third = Solve(B, [1, 0]);
Console.WriteLine($"rank of the pair: {MatrixRank(B)}");
Console.WriteLine("(1, 0) = " + Show(third) + " in b1, b2");
var three = FromColumns([1, 1], [1, -1], [1, 0]);
Console.WriteLine("free combinations of the three:\n" + Show(NullSpace(three)));
```

```text
rank of the pair: 2
(1, 0) = [0.5000 0.5000] in b1, b2
free combinations of the three:
[ -0.5 ]
[ -0.5 ]
[    1 ]
```

## Check

With the redundant arrow, coordinates are no longer unique:

```ndsharp
var n = Column(NullSpace(three), 0);
double[] first = [0.5, 0.5, 0];
var second = first.Map(n, (p, q) => p + q);
Console.WriteLine($"{Show(first)} and {Show(second)} give {Show(Multiply(three, first))} and {Show(Multiply(three, second))}");
Check(MatrixRank(B) == 2 && Norm(Multiply(three, first).Map(Multiply(three, second), (p, q) => p - q)) < 1e-12, "two sets of weights");
```

```text
[0.5000 0.5000 0.0000] and [0.0000 0.0000 1.0000] give [1.0000 0.0000] and [1.0000 0.0000]
```

### Answer

The pair is a basis. With $(1,0)$ added it still spans but is no longer independent: not a basis.

## Limits

A space has infinitely many bases. Choosing a good one is half of linear algebra (part 8).

## Exercises

1. Give a basis of the line $y = 3x$.
2. And of the plane $x + y + z = 0$.

### Solutions

1. $\{(1,3)\}$.
2. $\{(-1,1,0), (-1,0,1)\}$.

## Summary

- Basis: independent and spanning.
- Coordinates in a basis are unique.
