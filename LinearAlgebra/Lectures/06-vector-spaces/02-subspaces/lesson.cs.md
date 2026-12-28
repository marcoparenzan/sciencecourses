# 6.2 Subspaces

**Question.** Which of these sets of the plane is a subspace: $x + y = 0$, $x + y = 1$, $xy = 0$?

**You need:** 6.1. **You get:** the test for a space inside a space.

## The picture

```ndsharp
double[] t = Linspace(-3, 3);
NewFigure(12, 4);
Subplot(1, 3, 1); Plot(t, t.Map(x => -x), Blue, 2); Arrow([1.0, -1.0], Black); Grid(); AxisEqual(); Title("x + y = 0");
Subplot(1, 3, 2); Plot(t, t.Map(x => 1 - x), Orange, 2); Arrow([1.0, 0.0], Black); Arrow([2.0, 0.0], Gray, width: 1); Grid(); AxisEqual(); Title("x + y = 1");
Subplot(1, 3, 3); Plot(t, Zeros(t.Length), Green, 2); Plot(Zeros(t.Length), t, Green, 2); Arrow([2.0, 0.0], Black); Arrow([0.0, 2.0], Black); Arrow([2.0, 2.0], Orange); Grid(); AxisEqual(); Title("x y = 0");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

In the middle, twice an element leaves the line. On the right, the sum of two elements leaves the cross.

## Equations

A non-empty subset $S$ is a **subspace** when

$$u, v \in S \Rightarrow u + v \in S, \qquad v \in S \Rightarrow a v \in S \tag{1}$$

So it contains $0$. The subspaces of the plane are $\{0\}$, the lines through the origin and the plane; of space, also the planes through the origin.

## Compute

```ndsharp
bool Closed(Func<double[], bool> inside, double[] u, double[] v)
    => inside(u.Map(v, (a, b) => a + b)) && inside(u.Map(a => 2 * a)) && inside(u.Map(a => 0 * a));
bool a = Closed(p => p[0] + p[1] == 0, [1, -1], [3, -3]);
bool b = Closed(p => p[0] + p[1] == 1, [1, 0], [0, 1]);
bool c = Closed(p => p[0] * p[1] == 0, [2, 0], [0, 2]);
Console.WriteLine($"x+y=0: {a}, x+y=1: {b}, xy=0: {c}");
```

```text
x+y=0: True, x+y=1: False, xy=0: False
```

## Check

```ndsharp
Check(a && !b && !c, "only the first");
Console.WriteLine("as the figure says");
```

```text
as the figure says
```

### Answer

Only $x + y = 0$.

## Limits

One counterexample shows that a set is not a subspace. To show that it is one, (1) must hold for all elements, by algebra.

## Exercises

1. Is the intersection of two subspaces a subspace?
2. Is their union?

### Solutions

1. Yes.
2. Only when one contains the other.

## Summary

- Subspace: closed under sums and multiples.
- It passes through the origin and is flat.
