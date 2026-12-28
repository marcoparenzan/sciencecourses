# 9.2 Orthogonal complements

**Question.** Split $(3,0,3)$ into a part along $(1,2,2)$ and a part at right angles to it.

**You need:** 9.1, 7.2. **You get:** the split of a space into two perpendicular parts.

## The picture

```ndsharp
double[] a = [1, 2, 2], v = [3, 0, 3];
var along = a.Map(x => Dot(v, a) / Dot(a, a) * x);
var rest = v.Map(along, (p, q) => p - q);
NewFigure(7, 6);
Space(3, 22, -10);
Plane(1, 2, 2, 0, Gray, 0.3);
Arrow3(v, Black, label: "v"); Arrow3(along, Blue, label: "along a"); Arrow3(rest, Orange, label: "in the plane");
Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

The **orthogonal complement** $S^\perp$ holds all vectors at right angles to $S$. In $\mathbb{R}^n$:

$$\dim S + \dim S^\perp = n, \qquad (S^\perp)^\perp = S \tag{1}$$

and every $v$ splits in exactly one way as $v = s + t$ with $s \in S$, $t \in S^\perp$. The complement of the span of the columns of $A$ is $N(A^\mathsf{T})$.

## Compute

```ndsharp
var complement = NullSpace(Matrix([1, 2, 2]));
Console.WriteLine("basis of the complement:\n" + Show(complement));
Console.WriteLine($"along = {Show(along, "0.##")}, rest = {Show(rest, "0.##")}");
```

```text
basis of the complement:
[ -2  -2 ]
[  1   0 ]
[  0   1 ]
along = [1 2 2], rest = [2 -2 1]
```

## Check

```ndsharp
Console.WriteLine($"a.rest = {Dot(a, rest):0.##}");
Check(Abs(Dot(a, rest)) < 1e-12 && complement.GetLength(1) == 2, "complement");
Check(Norm(along.Map(new double[] { 1, 2, 2 }, (p, q) => p - q)) < 1e-12 && Norm(rest.Map(new double[] { 2, -2, 1 }, (p, q) => p - q)) < 1e-12, "the two parts");
```

```text
a.rest = 0
```

### Answer

$(3,0,3) = (1,2,2) + (2,-2,1)$.

## Limits

A complement is not the set-theoretic "everything else": $S^\perp$ is a subspace, and most vectors are in neither.

## Exercises

1. What is the complement of the whole space?
2. Of the plane $x = 0$?

### Solutions

1. $\{0\}$.
2. The $x$ axis.

## Summary

- $S \oplus S^\perp$ is the whole space.
- Dimensions add up.
