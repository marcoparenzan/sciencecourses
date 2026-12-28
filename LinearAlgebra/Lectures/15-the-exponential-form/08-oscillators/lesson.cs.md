# 15.8 Oscillators and coupled oscillators

**Question.** Two equal masses on three equal springs: at which frequencies can they swing in step?

**You need:** 15.6, 13.1. **You get:** normal modes.

## The picture

```ndsharp
double[,] K = Matrix([2, -1], [-1, 2]);
var (values, modes) = EigSymmetric(K);
var t = Linspace(0, 20, 400);
double w1 = Sqrt(values[1]), w2 = Sqrt(values[0]);
var first = t.Map(s => 0.5 * (Cos(w1 * s) + Cos(w2 * s)));
var second = t.Map(s => 0.5 * (Cos(w1 * s) - Cos(w2 * s)));
NewFigure(9, 4.5);
Plot(t, first, Blue, label: "mass 1"); Plot(t, second, Orange, label: "mass 2");
XLabel("t"); Legend("lower right"); Title("push mass 1: the energy travels");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

With unit masses and springs:

$$x'' = -Kx, \qquad K = \begin{bmatrix}2&-1\\-1&2\end{bmatrix} \tag{1}$$

Try $x = v\cos\omega t$: then $Kv = \omega^2 v$. Frequencies are square roots of eigenvalues, shapes are eigenvectors.

## Compute

```ndsharp
Console.WriteLine($"omega = {w1:0.####} and {w2:0.####}");
Console.WriteLine("modes (columns):\n" + Show(modes));
```

```text
omega = 1 and 1.7321
modes (columns):
[  0.7071  0.7071 ]
[ -0.7071  0.7071 ]
```

## Check

```ndsharp
Check(Abs(w1 - 1) < 1e-9 && Abs(w2 - Sqrt(3)) < 1e-9, "1 and sqrt 3");
var run = Ode((s, y) => [y[2], y[3], -2 * y[0] + y[1], y[0] - 2 * y[1]], 0, 10, [1, 0, 0, 0], rtol: 1e-9, atol: 1e-12);
Check(Abs(run.Y[0][^1] - 0.5 * (Cos(10 * w1) + Cos(10 * w2))) < 1e-3, "two modes added");
Console.WriteLine("two normal modes");
```

```text
two normal modes
```

### Answer

At $\omega = 1$ (together) and $\omega = \sqrt3$ (opposite).

## Limits

Real oscillators are damped and, for large swings, not linear.

## Exercises

1. Which mode does not stretch the middle spring?
2. How many modes for ten masses?

### Solutions

1. The one where both move together.
2. Ten.

## Summary

- A coupled system is independent oscillators seen in another basis.
