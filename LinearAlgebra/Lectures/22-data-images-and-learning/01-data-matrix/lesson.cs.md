# 22.1 A data set is a matrix

**Question.** Five students, three marks each: what are the two readings of the table?

**You need:** 4.1. **You get:** rows as points, columns as variables.

## The picture

```ndsharp
var X = Matrix([8, 7, 6], [6, 6, 5], [9, 9, 8], [5, 4, 5], [7, 7, 6]);
NewFigure(7, 6);
Space(10, 20, -55);
for (int i = 0; i < 5; i++) Point3(Row(X, i), Blue, 60);
Title("five students as points in the space of marks");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$X \in \mathbb{R}^{n\times p}: \quad \text{row } i = \text{one observation}, \quad \text{column } j = \text{one variable} \tag{1}$$

Rows: $n$ points in $\mathbb{R}^p$. Columns: $p$ arrows in $\mathbb{R}^n$. Centring subtracts the mean of each column.

## Compute

```ndsharp
var means = Arange(3).Map(j => Column(X, (int)j).Average());
var centred = Matrix(Arange(5).Map(i => Row(X, (int)i).Map(means, (a, m) => a - m)));
Console.WriteLine($"means {Show(means, "0.##")}");
Console.WriteLine("centred =\n" + Show(centred));
Console.WriteLine($"rank {MatrixRank(centred)}");
```

```text
means [7 6.6 6]
centred =
[  1   0.4   0 ]
[ -1  -0.6  -1 ]
[  2   2.4   2 ]
[ -2  -2.6  -1 ]
[  0   0.4   0 ]
rank 3
```

## Check

```ndsharp
for (int j = 0; j < 3; j++) Check(Abs(Column(centred, j).Sum()) < 1e-9, "columns sum to zero");
Console.WriteLine("centred data");
```

```text
centred data
```

### Answer

As five points in the space of subjects, or as three arrows in the space of students.

## Limits

The marks are invented. Variables in different units need rescaling before comparing.

## Exercises

1. Largest possible rank after centring $n$ points?
2. What does an angle between centred columns measure?

### Solutions

1. $\min(n-1, p)$.
2. Their correlation (22.2).

## Summary

- One table, two geometries.
