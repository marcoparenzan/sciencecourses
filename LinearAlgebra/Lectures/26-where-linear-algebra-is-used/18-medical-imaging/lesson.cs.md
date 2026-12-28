# 26.18 Tomography and medical imaging

**Question.** Can a picture be rebuilt from the sums along its lines?

**You need:** 9.3, 17.7.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Computed tomography | rays × pixels | least squares, projections (9.3) |
| Magnetic resonance | Fourier matrix | inverse FFT (19.5) |
| Removing blur and noise | ill-conditioned matrix | truncated SVD (17.8) |
| Separating signals in recordings | mixing matrix | SVD (17.3) |

## The picture

```ndsharp
double[] truth = [0, 1, 0, 1, 3, 1, 0, 1, 2];                       // a 3 x 3 picture, row by row
var rays = new List<double[]>();
double[] Ray(Func<int, int, bool> on) => Arange(9).Map(k => on((int)k / 3, (int)k % 3) ? 1.0 : 0.0);
for (int a = 0; a < 3; a++) { rays.Add(Ray((i, j) => i == a)); rays.Add(Ray((i, j) => j == a)); }
for (int d = -2; d <= 2; d++) rays.Add(Ray((i, j) => i - j == d));
for (int d = 0; d <= 4; d++) rays.Add(Ray((i, j) => i + j == d));
var sums = rays.Select(r => Dot(r, truth)).ToArray();
double[] x = new double[9];
for (int sweep = 0; sweep < 500; sweep++)
    foreach (var (r, s) in rays.Zip(sums)) { double c = (s - Dot(r, x)) / Dot(r, r); x = x.Map(r, (v, a) => v + c * a); }
NewFigure(9, 4.5);
Subplot(1, 2, 1); Image(Arange(3).Map(i => truth[((int)i * 3)..((int)i * 3 + 3)]), 0, 3, 0, 3, topFirst: true, min: 0, max: 3); AxisEqual(); Title("object");
Subplot(1, 2, 2); Image(Arange(3).Map(i => x[((int)i * 3)..((int)i * 3 + 3)]), 0, 3, 0, 3, topFirst: true, min: 0, max: 3); AxisEqual(); Title("from 16 line sums");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

Each ray gives one equation $r_k^\mathsf{T}x = s_k$. **Kaczmarz's method** projects the current picture onto one of these hyperplanes after another:

$$x \leftarrow x + \frac{s_k - r_k^\mathsf{T}x}{|r_k|^2}\,r_k \tag{1}$$

## Compute

```ndsharp
Console.WriteLine($"{rays.Count} equations, {x.Length} unknowns, rank {MatrixRank(Matrix(rays.ToArray()))}");
Console.WriteLine($"rebuilt {Show(x, "0.###")}");
```

```text
16 equations, 9 unknowns, rank 9
rebuilt [0 1 0 1 3 1 0 1 2]
```

## Check

```ndsharp
Check(Norm(x.Map(truth, (a, b) => a - b)) < 1e-6, "rebuilt");
Console.WriteLine("the picture is recovered");
```

```text
the picture is recovered
```

### Answer

Yes, when the rays give as many independent equations as there are pixels.

## Limits

Real scans have millions of pixels and noisy data: one stops early or penalises rough pictures.
