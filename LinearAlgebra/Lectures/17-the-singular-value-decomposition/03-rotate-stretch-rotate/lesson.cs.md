# 17.3 A = UΣVᵀ: rotate, stretch, rotate

**Question.** Can any $2\times2$ matrix be done as two turns (or mirrors) and one stretch?

**You need:** 17.2, 3.1. **You get:** the decomposition as three movements.

## The picture

```ndsharp
double[,] A = Matrix([1, 1], [0, 1]);
var (U, S, Vt) = Svd(A);
var D = Matrix([S[0], 0], [0, S[1]]);
var steps = new (string Name, double[,] M)[] { ("start", Identity(2)), ("V^T", Vt), ("Σ V^T", Multiply(D, Vt)), ("U Σ V^T", Multiply(U, Multiply(D, Vt))) };
var t = Linspace(0, 2 * PI, 200);
NewFigure(12, 3.5);
for (int k = 0; k < 4; k++)
{
    Subplot(1, 4, k + 1);
    var M = steps[k].M;
    var image = t.Map(a => Multiply(M, new[] { Cos(a), Sin(a) }));
    Plot(image.Map(p => p[0]), image.Map(p => p[1]), Gray);
    Arrow(Column(M, 0), Blue); Arrow(Column(M, 1), Orange);
    AxisEqual(); XLim(-1.8, 1.8); YLim(-1.8, 1.8); Title(steps[k].Name);
}
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

For any $m \times n$ matrix

$$A = U\Sigma V^\mathsf{T} = \sum_k \sigma_k u_k v_k^\mathsf{T} \tag{1}$$

with $U$, $V$ orthogonal and $\Sigma$ diagonal, not negative.

## Compute

```ndsharp
Console.WriteLine($"stretches {Show(S)}");
Console.WriteLine($"det U = {Det(U):0}, det V = {Det(Vt):0}");
Console.WriteLine("U S V^T =\n" + Show(steps[3].M));
```

```text
stretches [1.6180 0.6180]
det U = 1, det V = 1
U S V^T =
[ 1  1 ]
[ 0  1 ]
```

## Check

```ndsharp
Check(Subtract(steps[3].M, A).Cast<double>().All(v => Abs(v) < 1e-9), "rebuilt");
double phi = (1 + Sqrt(5)) / 2;
Check(Abs(S[0] - phi) < 1e-9 && Abs(S[1] - 1 / phi) < 1e-9, "golden ratio");
Console.WriteLine("even a shear is turn, stretch, turn");
```

```text
even a shear is turn, stretch, turn
```

### Answer

Yes, always. For the shear the stretches are the golden ratio and its inverse.

## Limits

$U$ or $V$ may be a mirror rather than a turn.

## Exercises

1. The SVD of a positive definite matrix?
2. $A^{-1}$ from (1)?

### Solutions

1. The spectral decomposition: $U = V = Q$.
2. $V\Sigma^{-1}U^\mathsf{T}$.

## Summary

- Every linear map is rotate, stretch along axes, rotate.
