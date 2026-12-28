# 4.5 A singular system seen both ways

**Question.** Three planes, no two parallel, and yet no common point. How?

**You need:** 4.3, 4.4. **You get:** what singular looks like by rows and by columns.

## The picture

```ndsharp
double[,] A = Matrix([1, 1, 0], [0, 1, 1], [1, 2, 1]);

NewFigure(12, 5.5);
Subplot(1, 2, 1);
Space(3, 25, 20);
Planes([[1, 1, 0, 1], [0, 1, 1, 1], [1, 2, 1, -1]]);
Title("three planes");
Subplot(1, 2, 2);
Space(3, 35.3, -45);      // looking along (1, -1, 1), the direction of the three lines
Planes([[1, 1, 0, 1], [0, 1, 1, 1], [1, 2, 1, -1]], alpha: 1);
Title("seen along the prism: a triangle");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

```ndsharp
NewFigure(7, 6);
Space(2.5, 20, -60);
Plane(1, 1, -1, 0, Gray, 0.3);
Arrow3(Column(A, 0), Blue, label: "column 1");
Arrow3(Column(A, 1), Orange, label: "column 2");
Arrow3(Column(A, 2), Green, label: "column 3");
Arrow3([1, 1, -1], Black, label: "b, off the plane");
Legend("upper left"); Title("the three columns lie in one plane");
ShowFigure();
```

![Figure 2](lesson.cs_images/cell-003-1.png)

The planes cut each other in pairs along three parallel lines. The columns lie in one plane, so their combinations never leave it.

## Equations

Row 3 of $A$ is row 1 plus row 2. So the left sides satisfy the same relation, and a solution can exist only if the right sides do:

$$b_3 = b_1 + b_2 \tag{1}$$

By columns: $a_2 = a_1 + a_3$, and all three columns lie on the plane $z = x + y$. So $b$ is reachable only if $b_3 = b_1 + b_2$, the same condition (1).

## Compute

```ndsharp
Console.WriteLine($"rank {MatrixRank(A)}, det {Det(A)}");
foreach (var b in new[] { new double[] { 1, 1, -1 }, [1, 1, 2] })
{
    var e = Rref(FromColumns(Column(A, 0), Column(A, 1), Column(A, 2), b));
    Console.WriteLine($"b = {Show(b)}:\n{Show(e.R)}\n{(e.Pivots.Contains(3) ? "no solution" : "infinitely many")}");
}
```

```text
rank 2, det 0
b = [1.0000 1.0000 -1.0000]:
[ 1  0  -1  0 ]
[ 0  1   1  0 ]
[ 0  0   0  1 ]
no solution
b = [1.0000 1.0000 2.0000]:
[ 1  0  -1  0 ]
[ 0  1   1  1 ]
[ 0  0   0  0 ]
infinitely many
```

## Check

```ndsharp
var n = Column(NullSpace(A), 0);
Console.WriteLine("A n = 0 for n = " + Show(n));
Check(Norm(Multiply(A, n)) < 1e-12, "null direction");
Check(Column(A, 1).SequenceEqual(Column(A, 0).Map(Column(A, 2), (a, c) => a + c)), "a2 = a1 + a3");
```

```text
A n = 0 for n = [1.0000 -1.0000 1.0000]
```

### Answer

One equation's left side is a combination of the others while its right side is not. The planes form a prism.

## Limits

Whether the columns satisfy $z = x + y$ is a property of this matrix. In general the plane of the columns is found as in 7.1.

## Exercises

1. For which $c$ does $b = (2, 3, c)$ have solutions?
2. When it has, how many?

### Solutions

1. $c = 5$.
2. Infinitely many: a line.

## Summary

- Singular by rows: the planes have no single common point.
- Singular by columns: the arrows do not fill space.
- The same condition on $b$ shows in both.
