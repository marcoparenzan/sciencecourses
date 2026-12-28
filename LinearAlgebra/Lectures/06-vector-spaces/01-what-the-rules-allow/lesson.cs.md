# 6.1 Vector spaces: what the rules allow

**Question.** The points with $x \ge 0$ and $y \ge 0$: are they a vector space?

**You need:** 1.2, 1.3. **You get:** the rules that make "arrows" out of many other things.

## The picture

```ndsharp
NewFigure();
Polygon([0, 4, 4, 0], [0, 0, 4, 4], Blue, 0.2, "the quadrant");
Arrow([2.0, 1.0], Blue, label: "v, inside");
Arrow([-2.0, -1.0], Orange, label: "(-1) v, outside");
Grid(); AxisEqual(); XLim(-4, 5); YLim(-3, 4.5); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

A **vector space** is a set in which we can add two elements and multiply one by a number, staying in the set, with the usual rules:

| Rule | Meaning |
|---|---|
| $u+v = v+u$, $(u+v)+w = u+(v+w)$ | order and brackets of sums |
| $v + 0 = v$, $v + (-v) = 0$ | a zero and opposites |
| $a(u+v) = au+av$, $(a+b)v = av+bv$ | distribution |
| $a(bv) = (ab)v$, $1v = v$ | scaling |

Anything that obeys them is a vector: arrows, lists, polynomials, matrices, sound signals.

## Compute

```ndsharp
bool InQuadrant(double[] v) => v[0] >= 0 && v[1] >= 0;
double[] u = [1, 3], v = [2, 1];
Console.WriteLine($"u + v inside: {InQuadrant(u.Map(v, (a, b) => a + b))}");
Console.WriteLine($"(-1) v inside: {InQuadrant(v.Map(a => -a))}");
```

```text
u + v inside: True
(-1) v inside: False
```

## Check

```ndsharp
Check(InQuadrant(u.Map(v, (a, b) => a + b)), "closed under sums");
Check(!InQuadrant(v.Map(a => -a)), "not closed under scaling");
Console.WriteLine("not a vector space");
```

```text
not a vector space
```

### Answer

No: sums stay inside, but $-v$ leaves the quadrant.

## Limits

The numbers that multiply can be real or complex; it must be said which. Complex ones are the home of quantum mechanics (18.1).

## Exercises

1. Are the whole numbers in the plane a real vector space?
2. Is $\{0\}$ one?

### Solutions

1. No: $\tfrac12 v$ can leave the set.
2. Yes, the smallest.

## Summary

- Two operations that stay in the set, with the usual rules.
- Everything proved about arrows then holds for all such things.
