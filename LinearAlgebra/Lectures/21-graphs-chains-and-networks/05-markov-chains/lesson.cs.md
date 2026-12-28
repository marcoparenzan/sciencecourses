# 21.5 Markov chains

**Question.** A walker on three rooms moves at random. Where is it in the long run?

**You need:** 13.1, 14.2. **You get:** stochastic matrices and the steady state.

## The picture

```ndsharp
double[,] P = Matrix([0, 0.5, 0.25], [0.5, 0, 0.25], [0.5, 0.5, 0.5]);
double[] p = [1, 0, 0];
var history = new List<double[]> { p };
for (int k = 0; k < 10; k++) history.Add(p = Multiply(P, p));
var step = Arange(history.Count);
NewFigure(8, 4.5);
foreach (var (i, color) in new[] { (0, Blue), (1, Orange), (2, Green) })
    Plot(step, history.Select(v => v[i]).ToArray(), color, style: "o-", label: $"room {i + 1}");
XLabel("steps"); YLabel("probability"); Legend("upper right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

Columns of $P$ are non-negative and sum to 1. Then 1 is an eigenvalue, all others have $|\lambda| \le 1$, and if every state can reach every other without a fixed period

$$P^kp \to \pi, \qquad P\pi = \pi \tag{1}$$

## Compute

```ndsharp
var pi = Column(NullSpace(Subtract(P, Identity(3))), 0);
pi = pi.Map(v => v / pi.Sum());
Console.WriteLine($"steady state {Show(pi, "0.####")}");
Console.WriteLine($"eigenvalues {Cx(Eig(P).Values, "0.###")}");
```

```text
steady state [0.25 0.25 0.5]
eigenvalues [1  0  -0.5]
```

## Check

```ndsharp
Check(pi.Map(new[] { 0.25, 0.25, 0.5 }, (a, b) => Abs(a - b)).Max() < 1e-9, "1/4 1/4 1/2");
Check(Norm(history[^1].Map(pi, (a, b) => a - b)) < 0.01, "approached");
Console.WriteLine("independent of the start");
```

```text
independent of the start
```

### Answer

In the third room half the time, in each of the others a quarter.

## Limits

A periodic chain oscillates and never settles; a disconnected one has several steady states.

## Exercises

1. Steady state of a symmetric $P$?
2. What sets the speed of convergence?

### Solutions

1. Uniform.
2. The second largest $|\lambda|$.

## Summary

- The long run is an eigenvector.
