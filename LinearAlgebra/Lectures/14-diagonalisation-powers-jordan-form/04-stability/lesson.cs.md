# 14.4 Stability of repeated steps

**Question.** When does $x_{k+1} = Ax_k$ die out?

**You need:** 14.2, 13.6. **You get:** the spectral radius.

## The picture

```ndsharp
var cases = new (string Name, double r)[] { ("radius 0.9", 0.9), ("radius 1", 1.0), ("radius 1.1", 1.1) };
double[,] Step(double r) => Scale(r, Matrix([Cos(0.4), -Sin(0.4)], [Sin(0.4), Cos(0.4)]));
NewFigure(6, 6);
foreach (var (k, (name, r)) in cases.Index())
{
    double[] x = [1, 0];
    var path = new List<double[]> { x };
    for (int i = 0; i < 30; i++) path.Add(x = Multiply(Step(r), x));
    Plot(path.Select(p => p[0]).ToArray(), path.Select(p => p[1]).ToArray(), new[] { Blue, Gray, Orange }[k], label: name);
}
AxisEqual(); Grid(); Legend("lower left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

The **spectral radius** is $\rho(A) = \max_k |\lambda_k|$. Then

$$A^k \to 0 \iff \rho(A) < 1 \tag{1}$$

With $\rho > 1$ some starts grow without bound. With $\rho = 1$ the eigenvectors decide.

## Compute

```ndsharp
double[,] B = Matrix([0.5, 10], [0, 0.5]);
var norms = new[] { 1, 5, 10, 40 }.Select(k => Power(B, k).Cast<double>().Max(Math.Abs)).ToArray();
Console.WriteLine($"rho = 0.5, largest entry of B^k at k = 1,5,10,40: {Show(norms, "G3")}");
```

```text
rho = 0.5, largest entry of B^k at k = 1,5,10,40: [10 3.12 0.195 7.28E-10]
```

## Check

```ndsharp
foreach (var (name, r) in cases) Check(Abs(Eig(Step(r)).Values[0].Magnitude - r) < 1e-9, name);
Check(norms[0] > 5 && norms[3] < 1e-8, "grows before it dies");
Console.WriteLine("decay if and only if rho < 1");
```

```text
decay if and only if rho < 1
```

### Answer

When every eigenvalue has modulus below 1.

## Limits

The limit says nothing about the way there: $B$ above first grows, and much.

## Exercises

1. $\rho$ of a rotation?
2. Does $\begin{bmatrix}1&1\\0&1\end{bmatrix}^k$ stay bounded?

### Solutions

1. 1.
2. No: the corner entry is $k$.

## Summary

- $\rho < 1$: everything dies out, though perhaps not at once.
