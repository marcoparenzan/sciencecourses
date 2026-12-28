# 4.4 One solution, none, or infinitely many

**Question.** Can a linear system have exactly two solutions?

**You need:** 4.1, 4.2. **You get:** the only three possibilities.

## The picture

```ndsharp
double[] t = Linspace(-1, 4);
void Panel(int k, Func<double, double> second, string title)
{
    Subplot(1, 3, k);
    Plot(t, t.Map(s => 2 - s), Blue, 4);
    Plot(t, t.Map(second), Orange, 2);
    Grid(); AxisEqual(); XLim(-1, 4); YLim(-2, 4); Title(title);
}
NewFigure(12, 4);
Panel(1, s => s, "one");
Panel(2, s => 2.5 - s, "none");
Panel(3, s => 2 - s, "infinitely many");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

Blue is $x + y = 2$ in all three. The orange line crosses it, runs beside it, or lies on it.

## Equations

Suppose $u$ and $v$ both solve $Ax = b$. Then for every $t$

$$A\big(u + t(v - u)\big) = b + t(b - b) = b \tag{1}$$

So **two solutions give a whole line of them**. A linear system has 0, 1 or infinitely many solutions.

## Compute

The reduced row echelon form of $[A \mid b]$ tells which case we are in: a pivot in the last column means $0 = 1$.

```ndsharp
void Classify(double[,] A, double[] b)
{
    var augmented = FromColumns(Column(A, 0), Column(A, 1), b);
    var e = Rref(augmented);
    string verdict = e.Pivots.Contains(2) ? "none" : e.Rank == 2 ? "one" : "infinitely many";
    Console.WriteLine(Show(e.R) + "  -> " + verdict);
}
Classify(Matrix([1, 1], [-1, 1]), [2, 0]);
Classify(Matrix([1, 1], [2, 2]), [2, 5]);
Classify(Matrix([1, 1], [2, 2]), [2, 4]);
```

```text
[ 1  0  1 ]
[ 0  1  1 ]  -> one
[ 1  1  0 ]
[ 0  0  1 ]  -> none
[ 1  1  2 ]
[ 0  0  0 ]  -> infinitely many
```

## Check

Two solutions of the third system, and the line through them:

```ndsharp
double[,] M = Matrix([1, 1], [2, 2]);
double[] u = [2, 0], v = [0, 2];
foreach (var s in new[] { -3.0, 0.5, 7 })
{
    var p = u.Map(v, (a, c) => a + s * (c - a));
    Console.WriteLine($"{Show(p)} gives {Show(Multiply(M, p))}");
    Check(Multiply(M, p).SequenceEqual(new double[] { 2, 4 }), "still a solution");
}
```

```text
[8.0000 -6.0000] gives [2.0000 4.0000]
[1.0000 1.0000] gives [2.0000 4.0000]
[-12.0000 14.0000] gives [2.0000 4.0000]
```

### Answer

No. With two, every point of the line through them solves it too.

## Limits

This is special to linear equations: $x^2 = 4$ has exactly two solutions.

## Exercises

1. How many solutions has $x + y + z = 1$, $x + y + z = 2$?
2. Can $Ax = 0$ have none?

### Solutions

1. None: two parallel planes.
2. No: $x = 0$ always solves it.

## Summary

- 0, 1 or infinitely many.
- A pivot in the column of $b$: none. A free unknown: infinitely many.
