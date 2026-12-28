# 20.5 Iterative solvers: Jacobi and Gauss-Seidel

**Question.** How can a system be solved by repeatedly correcting a guess?

**You need:** 14.4, 4.1. **You get:** the simplest iterations and when they converge.

## The picture

Gauss-Seidel moves to one line, then to the other.

```ndsharp
double[,] A = Matrix([2, 1], [1, 2]);
double[] b = [3, 3];
double[] x = [3, 2];
var path = new List<double[]> { (double[])x.Clone() };
for (int k = 0; k < 5; k++)
{
    x[0] = (b[0] - x[1]) / 2; path.Add((double[])x.Clone());
    x[1] = (b[1] - x[0]) / 2; path.Add((double[])x.Clone());
}
NewFigure(6, 6);
var s = Linspace(0, 3, 2);
Plot(s, s.Map(v => 3 - 2 * v), Gray); Plot(s, s.Map(v => (3 - v) / 2), Gray);
Plot(path.Select(p => p[0]).ToArray(), path.Select(p => p[1]).ToArray(), Blue, style: "o-", label: "Gauss-Seidel");
AxisEqual(); XLim(0, 3.2); YLim(0, 2.6); Legend("upper right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

Split $A = M - N$ with $M$ easy, and iterate $Mx_{k+1} = Nx_k + b$. The error obeys $e_{k+1} = M^{-1}Ne_k$, so it converges exactly when

$$\rho(M^{-1}N) < 1 \tag{1}$$

Jacobi: $M$ = diagonal. Gauss-Seidel: $M$ = lower triangle.

## Compute

```ndsharp
var jacobi = Multiply(Inverse(Matrix([2, 0], [0, 2])), Matrix([0, -1], [-1, 0]));
var seidel = Multiply(Inverse(Matrix([2, 0], [1, 2])), Matrix([0, -1], [0, 0]));
double Rho(double[,] M) => Eig(M).Values.Max(z => z.Magnitude);
Console.WriteLine($"spectral radius: Jacobi {Rho(jacobi):0.###}, Gauss-Seidel {Rho(seidel):0.###}");
Console.WriteLine($"after 5 sweeps: {Show(x, "0.######")}");
```

```text
spectral radius: Jacobi 0.5, Gauss-Seidel 0.25
after 5 sweeps: [0.998047 1.000977]
```

## Check

```ndsharp
Check(Abs(Rho(jacobi) - 0.5) < 1e-6 && Abs(Rho(seidel) - 0.25) < 1e-6, "1/2 and 1/4");
Check(Abs(x[0] - 1) < 0.01 && Abs(x[1] - 1) < 0.01, "converging to (1,1)");
Console.WriteLine("Gauss-Seidel twice as fast here");
```

```text
Gauss-Seidel twice as fast here
```

### Answer

Solve each equation for its own unknown using the latest values of the others, and repeat.

## Limits

It may diverge. Diagonal dominance, or (for Gauss-Seidel) positive definiteness, guarantees convergence.

## Exercises

1. Swap the two equations: what happens?
2. Cost of one sweep for a sparse matrix?

### Solutions

1. The radius becomes 2: divergence.
2. Proportional to the non-zeros.

## Summary

- Convergence is a spectral radius below 1.
