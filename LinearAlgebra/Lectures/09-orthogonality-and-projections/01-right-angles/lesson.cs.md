# 9.1 Right angles between vectors and between subspaces

**Question.** Are the floor and a wall of a room orthogonal subspaces?

**You need:** 1.5, 6.2. **You get:** what it means for whole spaces to be perpendicular.

## The picture

```ndsharp
NewFigure(7, 6);
Space(2, 25, -50);
Planes([[0, 0, 1, 0], [1, 0, 0, 0]]);
Arrow3([0, 1.5, 0], Black, label: "in both");
Legend("upper left"); Title("floor and wall share a line");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

Two vectors are **orthogonal** when $u \cdot v = 0$. Two subspaces $S$ and $T$ are orthogonal when

$$s \cdot t = 0 \quad \text{for every } s \in S,\ t \in T \tag{1}$$

A vector in both would have $s \cdot s = 0$, so **orthogonal subspaces meet only in 0**. It is enough to test (1) on the basis vectors.

## Compute

```ndsharp
double[,] floor = FromColumns([1, 0, 0], [0, 1, 0]);
double[,] wall = FromColumns([0, 1, 0], [0, 0, 1]);
Console.WriteLine("dot products of the basis vectors:\n" + Show(Multiply(Transpose(floor), wall)));
Console.WriteLine($"(1,2,2).(2,1,-2) = {Dot([1, 2, 2], [2, 1, -2])}");
```

```text
dot products of the basis vectors:
[ 0  0 ]
[ 1  0 ]
(1,2,2).(2,1,-2) = 0
```

## Check

```ndsharp
Check(Dot([0, 1, 0], [0, 1, 0]) != 0 && Multiply(Transpose(floor), wall).Cast<double>().Any(v => v != 0), "not orthogonal");
Console.WriteLine("floor and wall are not orthogonal subspaces");
```

```text
floor and wall are not orthogonal subspaces
```

### Answer

No. They meet at right angles as surfaces, but share a line, and a vector of that line is not orthogonal to itself.

## Limits

Orthogonal subspaces of space have dimensions adding to at most 3: a plane and a line can be, two planes cannot.

## Exercises

1. Which line is orthogonal to the floor?
2. Is $\{0\}$ orthogonal to every subspace?

### Solutions

1. The $z$ axis.
2. Yes.

## Summary

- Orthogonal subspaces: every vector of one is at right angles to every vector of the other.
- They intersect only in 0.
