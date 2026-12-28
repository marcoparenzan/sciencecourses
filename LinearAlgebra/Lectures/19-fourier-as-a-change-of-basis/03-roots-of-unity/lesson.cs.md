# 19.3 The roots of unity as a basis

**Question.** Are the sampled waves $e^{2\pi ijk/8}$ orthogonal?

**You need:** 12.6, 18.1. **You get:** the finite Fourier basis.

## The picture

```ndsharp
var I = Complex.ImaginaryOne;
Complex[] Wave(int f, int n) => Arange(n).Map(k => Complex.Exp(2 * PI * I * f * (int)k / n));
var k8 = Arange(8);
NewFigure(9, 6);
foreach (var (row, f) in new[] { 0, 1, 2, 4 }.Index())
{
    Subplot(4, 1, row + 1);
    Stem(k8, Real(Wave(f, 8)), Blue); YLim(-1.3, 1.3); Title($"frequency {f}, real part");
}
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$w_f[k] = e^{2\pi i fk/n}, \qquad \langle w_f, w_g\rangle = n\,\delta_{fg} \tag{1}$$

because a sum of all the $n$-th roots of unity, other than all ones, is zero. So $w_f/\sqrt n$ is an orthonormal basis of $\mathbb{C}^n$.

## Compute

```ndsharp
var G = new Complex[8, 8];
for (int f = 0; f < 8; f++) for (int g = 0; g < 8; g++) G[f, g] = Inner(Wave(f, 8), Wave(g, 8));
Console.WriteLine(Show(G, "0"));
```

```text
[ 8  0  0  0  0  0  0  0 ]
[ 0  8  0  0  0  0  0  0 ]
[ 0  0  8  0  0  0  0  0 ]
[ 0  0  0  8  0  0  0  0 ]
[ 0  0  0  0  8  0  0  0 ]
[ 0  0  0  0  0  8  0  0 ]
[ 0  0  0  0  0  0  8  0 ]
[ 0  0  0  0  0  0  0  8 ]
```

## Check

```ndsharp
for (int f = 0; f < 8; f++) for (int g = 0; g < 8; g++) Check((G[f, g] - (f == g ? 8 : 0)).Magnitude < 1e-9, "orthogonal");
Console.WriteLine("eight perpendicular waves");
```

```text
eight perpendicular waves
```

### Answer

Yes: their Gram matrix is $8I$.

## Limits

Frequencies $f$ and $f + n$ give the same samples: aliasing.

## Exercises

1. Which frequency is $(1,-1,1,-1,\dots)$?
2. Conjugate of $w_1$ for $n = 8$?

### Solutions

1. $n/2$.
2. $w_7$.

## Summary

- $n$ samples, $n$ orthogonal waves.
