# 20.6 Conjugate gradients

**Question.** Can a symmetric positive definite system of size $n$ be solved in $n$ steps of multiplication?

**You need:** 16.5, 9.4. **You get:** the standard iterative method.

## The picture

Steepest descent zig-zags; conjugate gradients arrive in two steps in the plane.

```ndsharp
double[,] A = Matrix([8, 2], [2, 1]);
double[] b = [0, 0];
double[] start = [-1, 4];
var sd = new List<double[]> { start };
var x = start;
for (int k = 0; k < 8; k++)
{
    var r = b.Map(Multiply(A, x), (p, q) => p - q);
    double a = Dot(r, r) / Dot(r, Multiply(A, r));
    sd.Add(x = x.Map(r, (p, q) => p + a * q));
}
List<double[]> Cg(double[,] M, double[] rhs, double[] from, int steps)
{
    var path = new List<double[]> { from };
    var y = from; var r = rhs.Map(Multiply(M, y), (p, q) => p - q); var d = r;
    for (int k = 0; k < steps && Norm(r) > 1e-12; k++)
    {
        var Md = Multiply(M, d);
        double a = Dot(r, r) / Dot(d, Md);
        path.Add(y = y.Map(d, (p, q) => p + a * q));
        var next = r.Map(Md, (p, q) => p - a * q);
        double beta = Dot(next, next) / Dot(r, r);
        d = next.Map(d, (p, q) => p + beta * q); r = next;
    }
    return path;
}
var cg = Cg(A, b, start, 2);
NewFigure(6, 6);
var g = Linspace(-3, 3, 60);
Contour(g, Linspace(-2, 5, 60), Linspace(-2, 5, 60).Map(v => g.Map(u => 4 * u * u + 2 * u * v + 0.5 * v * v)), [0.5, 2, 4, 8, 16, 32], Gray);
Plot(sd.Select(p => p[0]).ToArray(), sd.Select(p => p[1]).ToArray(), Orange, style: "o-", label: "steepest descent");
Plot(cg.Select(p => p[0]).ToArray(), cg.Select(p => p[1]).ToArray(), Blue, 2, "o-", "conjugate gradients");
Legend("upper right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

Solving $Ax = b$ is minimising $\tfrac12x^\mathsf{T}Ax - b^\mathsf{T}x$. The directions are chosen **$A$-orthogonal**, $d_i^\mathsf{T}Ad_j = 0$, so each step never spoils the previous ones: at most $n$ steps.

## Compute

```ndsharp
Seed(13);
int n = 30;
var B = Matrix(Arange(n).Map(_ => Randn(n)));
var S = Add(Multiply(Transpose(B), B), Scale(30, Identity(n)));
var rhs = Randn(n);
var path = Cg(S, rhs, Zeros(n), n);
Console.WriteLine($"n = {n}: {path.Count - 1} steps, residual {Norm(rhs.Map(Multiply(S, path[^1]), (p, q) => p - q)):0.0E0}");
```

```text
n = 30: 23 steps, residual 6.3E-13
```

## Check

```ndsharp
Check(Norm(cg[^1]) < 1e-9, "two steps in two dimensions");
Check(Norm(rhs.Map(Multiply(S, path[^1]), (p, q) => p - q)) < 1e-6, "solved");
Console.WriteLine("only multiplications by A are needed");
```

```text
only multiplications by A are needed
```

### Answer

Yes, in exact arithmetic; in practice far fewer give a good answer.

## Limits

Positive definiteness is required, and rounding spoils the exact $n$-step property. Slow convergence is cured by preconditioning.

## Exercises

1. Steps when $A = cI$?
2. What does the method need of $A$?

### Solutions

1. One.
2. Only the ability to multiply by it.

## Summary

- Search directions orthogonal in the energy of $A$.
