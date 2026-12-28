# 6.3 Span

**Question.** With $u = (1,0,1)$ and $v = (0,1,1)$, can we build $(2,3,5)$? And $(1,1,1)$?

**You need:** 1.3, 6.2. **You get:** the subspace that some vectors generate.

## The picture

```ndsharp
double[] u = [1, 0, 1], v = [0, 1, 1];
NewFigure(7, 6);
Space(4.5, 30, -70);
Plane(1, 1, -1, 0, Gray, 0.35);
Arrow3(u, Blue, label: "u"); Arrow3(v, Orange, label: "v");
Arrow3([2, 3, 5], Black, label: "(2, 3, 5)");
Arrow3([1, 1, 1], Green, label: "(1, 1, 1)");
Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

The **span** of some vectors is the set of all their linear combinations:

$$\operatorname{span}(u, v) = \{\, a u + b v \,\} \tag{1}$$

It is the smallest subspace that contains them. Here it is the plane $z = x + y$.

## Compute

$w$ is in the span exactly when adding it does not raise the rank:

```ndsharp
bool InSpan(double[] w) => MatrixRank(FromColumns(u, v, w)) == MatrixRank(FromColumns(u, v));
Console.WriteLine($"(2, 3, 5): {InSpan([2, 3, 5])}");
Console.WriteLine($"(1, 1, 1): {InSpan([1, 1, 1])}");
```

```text
(2, 3, 5): True
(1, 1, 1): False
```

## Check

```ndsharp
var built = u.Map(v, (a, b) => 2 * a + 3 * b);
Console.WriteLine("2u + 3v = " + Show(built, "0"));
Check(built.SequenceEqual(new double[] { 2, 3, 5 }) && InSpan([2, 3, 5]) && !InSpan([1, 1, 1]), "membership");
```

```text
2u + 3v = [2 3 5]
```

### Answer

$(2,3,5) = 2u + 3v$. $(1,1,1)$ cannot be built: it is off the plane $z = x+y$.

## Limits

Rank decided in floating point needs a tolerance: a vector very close to the plane may be counted in it.

## Exercises

1. What is the span of $(1, 2)$ and $(2, 4)$?
2. Can two vectors span $\mathbb{R}^3$?

### Solutions

1. The line through $(1,2)$.
2. No: at most a plane.

## Summary

- Span: all combinations.
- It is a subspace, a flat through the origin.
