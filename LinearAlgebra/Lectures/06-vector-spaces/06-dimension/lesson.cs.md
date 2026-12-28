# 6.6 Dimension

**Question.** What is the dimension of the plane $x + y + z = 0$?

**You need:** 6.5. **You get:** the one number that measures the size of a space.

## The picture

```ndsharp
NewFigure(7, 6);
Space(2, 22, 20);
Plane(1, 1, 1, 0, Gray, 0.35);
Arrow3([-1, 1, 0], Blue, label: "basis 1"); Arrow3([-1, 0, 1], Orange);
Arrow3([1, -1, 0], Green, label: "basis 2"); Arrow3([1, 1, -2], Black);
Legend("upper left"); Title("two bases of the same plane, two arrows each");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

**All bases of a space have the same number of elements.** That number is the **dimension**. In a space of dimension $d$:

- more than $d$ vectors are dependent;
- fewer than $d$ cannot span;
- $d$ independent vectors are automatically a basis.

## Compute

The plane is the null space of the $1\times3$ matrix $[1\;1\;1]$:

```ndsharp
var basis = NullSpace(Matrix([1, 1, 1]));
Console.WriteLine(Show(basis));
Console.WriteLine($"dimension {basis.GetLength(1)}");
```

```text
[ -1  -1 ]
[  1   0 ]
[  0   1 ]
dimension 2
```

## Check

A second basis must be expressible with the first, and the two together still have rank 2:

```ndsharp
var both = FromColumns(Column(basis, 0), Column(basis, 1), [1, -1, 0], [1, 1, -2]);
Console.WriteLine($"rank of the four vectors: {MatrixRank(both)}");
Check(basis.GetLength(1) == 2 && MatrixRank(both) == 2, "dimension 2");
```

```text
rank of the four vectors: 2
```

### Answer

2: a plane needs two numbers to say where we are.

## Limits

Some spaces need infinitely many basis elements, such as all polynomials. Part 19 and part 24 touch them.

## Exercises

1. What is the dimension of $\{0\}$?
2. Of the solutions of $x + y + z + w = 0$?

### Solutions

1. 0: the empty basis.
2. 3.

## Summary

- Dimension: the number of elements of any basis.
- It counts the independent directions.
