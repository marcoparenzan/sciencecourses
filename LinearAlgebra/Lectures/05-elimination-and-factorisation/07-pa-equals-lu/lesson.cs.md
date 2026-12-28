# 5.7 PA = LU and many right-hand sides

**Question.** We must solve the same matrix with a thousand different right-hand sides. Do we eliminate a thousand times?

**You need:** 5.4, 5.6. **You get:** factor once, solve cheaply.

## The picture

Solving with the factors is two easy walks:

| Step | System | Cost |
|---|---|---|
| once | $PA = LU$ | about $n^3/3$ |
| each $b$ | $Lc = Pb$, forwards | about $n^2/2$ |
| each $b$ | $Ux = c$, backwards | about $n^2/2$ |

```ndsharp
double[] sizes = Arange(1, 101);
NewFigure();
Plot(sizes, sizes.Map(n => n * n * n / 3), Orange, 2, label: "factor: n^3 / 3");
Plot(sizes, sizes.Map(n => n * n), Blue, 2, label: "solve: n^2");
Grid(); XLabel("n"); YLabel("multiplications"); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$PA = LU \quad\Rightarrow\quad Ax = b \iff LUx = Pb \tag{1}$$

## Compute

```ndsharp
(int[] Order, double[,] LU) Factor(double[,] a)
{
    int n = a.GetLength(0);
    var m = (double[,])a.Clone();
    var order = Enumerable.Range(0, n).ToArray();
    for (int k = 0; k < n; k++)
    {
        int best = k;
        for (int i = k + 1; i < n; i++) if (Abs(m[i, k]) > Abs(m[best, k])) best = i;
        for (int j = 0; j < n; j++) (m[k, j], m[best, j]) = (m[best, j], m[k, j]);
        (order[k], order[best]) = (order[best], order[k]);
        for (int i = k + 1; i < n; i++)
        {
            m[i, k] /= m[k, k];
            for (int j = k + 1; j < n; j++) m[i, j] -= m[i, k] * m[k, j];
        }
    }
    return (order, m);
}
double[] Substitute((int[] Order, double[,] LU) f, double[] b)
{
    int n = b.Length;
    var x = f.Order.Map(i => b[i]);
    for (int i = 1; i < n; i++) for (int j = 0; j < i; j++) x[i] -= f.LU[i, j] * x[j];
    for (int i = n - 1; i >= 0; i--) { for (int j = i + 1; j < n; j++) x[i] -= f.LU[i, j] * x[j]; x[i] /= f.LU[i, i]; }
    return x;
}
double[,] A = Matrix([0, 2, 1], [1, 1, 0], [2, 0, 1]);
var f = Factor(A);
Console.WriteLine("row order: " + Show(f.Order) + "\nL and U packed:\n" + Show(f.LU));
foreach (var b in new[] { new double[] { 7, 3, 5 }, [3, 2, 3], [1, 0, 0] })
    Console.WriteLine($"b = {Show(b, "0")}  x = {Show(Substitute(f, b), "0.####")}");
```

```text
row order: [2 0 1]
L and U packed:
[   2    0   1 ]
[   0    2   1 ]
[ 0.5  0.5  -1 ]
b = [7 3 5]  x = [1 2 3]
b = [3 2 3]  x = [1 1 1]
b = [1 0 0]  x = [-0.25 0.25 0.5]
```

## Check

```ndsharp
Seed(7);
for (int k = 0; k < 100; k++)
{
    var b = Randn(3);
    Check(Norm(Multiply(A, Substitute(f, b)).Map(b, (p, q) => p - q)) < 1e-10, "solved");
}
Console.WriteLine("100 right-hand sides solved with one factorisation");
```

```text
100 right-hand sides solved with one factorisation
```

### Answer

No. We factor once; each new right-hand side costs only two substitutions.

## Limits

If the matrix changes, the factors are lost, except for special updates such as a change of rank one.

## Exercises

1. For $n = 1000$, about how many times cheaper is a solve than the factorisation?
2. Why keep $L$ and $U$ in one array?

### Solutions

1. About 300 times.
2. The ones of $L$ need not be stored, so both fit in the space of $A$.

## Summary

- $PA = LU$ exists for every invertible matrix.
- Factor once, substitute many times.
