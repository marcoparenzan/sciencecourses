# 14.3 Fibonacci and other recurrences

**Question.** How fast do the Fibonacci numbers grow?

**You need:** 14.2. **You get:** recurrences as matrix powers.

## The picture

Each step is the same linear movement of the pair $(F_{k+1}, F_k)$.

```ndsharp
double[,] F = Matrix([1, 1], [1, 0]);
double[] u = [1, 0];
var states = new List<double[]> { u };
for (int k = 0; k < 7; k++) states.Add(u = Multiply(F, u));
double phi = (1 + Sqrt(5)) / 2;
NewFigure(7, 5);
Plot([0, 24], [0, 24 / phi], Orange, label: "eigen-direction");
Plot(states.Select(p => p[0]).ToArray(), states.Select(p => p[1]).ToArray(), Blue, style: "o-", label: "(F(k+1), F(k))");
Grid(); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$u_{k+1} = \begin{bmatrix}1&1\\1&0\end{bmatrix}u_k, \qquad \lambda = \frac{1 \pm \sqrt5}{2} \tag{1}$$

Hence $F_k = (\varphi^k - \psi^k)/\sqrt5$ with $\varphi \approx 1.618$ and $\psi \approx -0.618$. The $\psi$ part dies out.

## Compute

```ndsharp
double psi = 1 - phi;
foreach (var k in new[] { 10, 20, 30 })
    Console.WriteLine($"F({k}) = {Power(F, k)[0, 1]:0}, formula {(Pow(phi, k) - Pow(psi, k)) / Sqrt(5):0.000}");
```

```text
F(10) = 55, formula 55.000
F(20) = 6765, formula 6765.000
F(30) = 832040, formula 832040.000
```

## Check

```ndsharp
Check(Power(F, 30)[0, 1] == 832040, "F30");
Check(Abs(Eig(F).Values[0].Real - phi) < 1e-9, "golden ratio");
Console.WriteLine("growth factor phi");
```

```text
growth factor phi
```

### Answer

By a factor $\varphi = (1+\sqrt5)/2 \approx 1.618$ each step.

## Limits

Doubles hold the integers exactly only up to $2^{53}$: beyond $F_{78}$ use integers.

## Exercises

1. The matrix for $u_{k+1} = 3u_k - 2u_{k-1}$?
2. Its eigenvalues?

### Solutions

1. $\begin{bmatrix}3&-2\\1&0\end{bmatrix}$.
2. 2 and 1.

## Summary

- A linear recurrence is a matrix power; the largest eigenvalue sets the growth.
