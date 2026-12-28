# 1.3 Linear combinations: what two arrows can reach

**Question.** A crane can move only along $a = (2, 1)$ and along $b = (1, 3)$, as far as it likes, forwards or backwards. Can it reach $(5, 10)$?

**You need:** 1.2. **You get:** linear combinations, and what set of places they fill.

## The picture

```ndsharp
double[] a = [2, 1], b = [1, 3];

NewFigure();
var px = new List<double>(); var py = new List<double>();
for (int i = -4; i <= 4; i++)
    for (int k = -4; k <= 4; k++) { px.Add(i * a[0] + k * b[0]); py.Add(i * a[1] + k * b[1]); }
Plot(px.ToArray(), py.ToArray(), Gray, style: "o", markerSize: 4);
Arrow(a, Blue, label: "a"); Arrow(b, Orange, label: "b");
Plot([5], [10], Black, style: "o", markerSize: 9, label: "target");
AxisEqual(); XLim(-6, 10); YLim(-4, 12); Legend("lower right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

The grey points are the combinations with whole weights. With all real weights they fill the whole plane.

## Equations

A **linear combination** of $a$ and $b$ is

$$x\,a + y\,b \tag{1}$$

with any numbers $x, y$. Reaching the target means

$$\begin{aligned} 2x + y &= 5 \\ x + 3y &= 10 \end{aligned} \tag{2}$$

## Compute

```ndsharp
double[] w = Solve(FromColumns(a, b), [5, 10]);
Console.WriteLine("weights: " + Show(w, "0.####"));
```

```text
weights: [1 3]
```

Now two arrows on one line, $a$ and $c = (4, 2) = 2a$:

```ndsharp
double[] c = [4, 2];
var qx = new List<double>(); var qy = new List<double>();
for (double x = -2; x <= 2; x += 0.5)
    for (double y = -1; y <= 1; y += 0.25) { qx.Add(x * a[0] + y * c[0]); qy.Add(x * a[1] + y * c[1]); }
NewFigure();
Plot(qx.ToArray(), qy.ToArray(), Gray, style: "o", markerSize: 4);
Arrow(c, Orange, label: "c = 2a"); Arrow(a, Blue, label: "a");
AxisEqual(); Grid(); Legend("upper left"); Title("dependent arrows fill only a line");
ShowFigure();
Console.WriteLine("rank of [a b] = " + MatrixRank(FromColumns(a, b)));
Console.WriteLine("rank of [a c] = " + MatrixRank(FromColumns(a, c)));
```

![Figure 2](lesson.cs_images/cell-006-1.png)

```text
rank of [a b] = 2
rank of [a c] = 1
```

## Check

```ndsharp
var reached = a.Map(b, (p, q) => w[0] * p + w[1] * q);
Console.WriteLine(Show(reached, "0.####"));
Check(Abs(reached[0] - 5) < 1e-12 && Abs(reached[1] - 10) < 1e-12, "target reached");
```

```text
[5 10]
```

### Answer

Yes: once along $a$ and three times along $b$.

## Limits

Two arrows fill the plane only when neither is a multiple of the other. In space, two arrows never fill everything: their combinations are at most a plane (6.3).

## Exercises

1. Reach $(3, 4)$ with $a$ and $b$.
2. Do $(1, 0)$, $(0, 1)$, $(1, 1)$ give more than the first two?

### Solutions

1. $x = 1$, $y = 1$.
2. No: the third is the sum of the first two.

## Summary

- $x a + y b$ is a linear combination.
- Two arrows on different lines reach every point of the plane, in one way.
- Two arrows on one line reach only that line.
