# 20.4 Why the normal equations lose digits

**Question.** Why not always fit data by solving $A^\mathsf{T}Ax = A^\mathsf{T}b$?

**You need:** 10.4, 17.8. **You get:** QR against normal equations.

## The picture

```ndsharp
var degrees = Arange(2, 11);
double[,] Vandermonde(int n) => Matrix(Linspace(0, 1, 30).Map(t => Arange(n).Map(k => Pow(t, k))));
double Condition(double[,] M) { var s = Svd(M).S; return s[0] / s[^1]; }
NewFigure(8, 4.5);
Semilogy(degrees, degrees.Map(n => Condition(Vandermonde((int)n))), Blue, style: "o-", label: "condition of A");
Semilogy(degrees, degrees.Map(n => Pow(Condition(Vandermonde((int)n)), 2)), Orange, style: "o-", label: "condition of AᵀA");
XLabel("number of powers"); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$\kappa(A^\mathsf{T}A) = \kappa(A)^2 \tag{1}$$

so about twice as many digits are lost. With $A = QR$ one solves $Rx = Q^\mathsf{T}b$, whose condition is $\kappa(A)$.

## Compute

```ndsharp
int n = 9;
var A = Vandermonde(n);
var truth = Ones(n);
var b = Multiply(A, truth);
var normal = Solve(Multiply(Transpose(A), A), Multiply(Transpose(A), b));
var q = new List<double[]>(); var R = new double[n, n];
for (int j = 0; j < n; j++)
{
    var v = Column(A, j);
    for (int i = 0; i < j; i++) { R[i, j] = Dot(q[i], v); v = v.Map(q[i], (p, w) => p - R[i, j] * w); }
    R[j, j] = Norm(v); q.Add(v.Map(p => p / R[j, j]));
}
var rest = (double[])b.Clone(); var qtb = new double[n];
for (int i = 0; i < n; i++) { qtb[i] = Dot(q[i], rest); rest = rest.Map(q[i], (p, w) => p - qtb[i] * w); }   // b is treated like one more column
var viaQr = Solve(R, qtb);
double eN = normal.Map(truth, (p, w) => Abs(p - w)).Max(), eQ = viaQr.Map(truth, (p, w) => Abs(p - w)).Max();
Console.WriteLine($"error, normal equations: {eN:0.0E0}");
Console.WriteLine($"error, QR:               {eQ:0.0E0}");
```

```text
error, normal equations: 1.0E-5
error, QR:               1.2E-11
```

## Check

```ndsharp
Check(eQ < eN / 50, "QR keeps many more digits");
Console.WriteLine("square the condition, lose the digits");
```

```text
square the condition, lose the digits
```

### Answer

Forming $A^\mathsf{T}A$ squares the condition number; QR or the SVD work on $A$ directly.

## Limits

For well-conditioned problems the normal equations are fine and cheaper.

## Exercises

1. $\kappa(A) = 10^8$: what is left of 16 digits with normal equations?
2. And with QR?

### Solutions

1. Essentially nothing.
2. About 8.

## Summary

- Never form $A^\mathsf{T}A$ when $A$ is nearly dependent.
