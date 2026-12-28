# 26.16 Biology and populations

**Question.** Young, adult and old animals reproduce and survive at given rates. Does the population grow?

**You need:** 13.2, 13.8, 14.4.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Age-structured populations | Leslie matrix | dominant eigenvalue (13.8) |
| Spread of an epidemic at its start | next-generation matrix | spectral radius (14.4) |
| Networks of genes and metabolism | stoichiometric matrix | null space (7.2) |
| Comparing many measurements | samples × genes | principal components (17.5) |

## The picture

```ndsharp
double[,] L = Matrix([0, 1.5, 1], [0.6, 0, 0], [0, 0.8, 0]);
var x = new List<double[]> { new double[] { 100, 0, 0 } };
for (int k = 0; k < 20; k++) x.Add(Multiply(L, x[^1]));
var year = Arange(x.Count);
NewFigure(8, 4.5);
foreach (var (i, color, label) in new[] { (0, Blue, "young"), (1, Orange, "adult"), (2, Green, "old") })
    Plot(year, x.Select(v => v[i]).ToArray(), color, label: label);
XLabel("years"); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$x_{k+1} = L x_k, \qquad L = \begin{bmatrix}0&1.5&1\\0.6&0&0\\0&0.8&0\end{bmatrix} \tag{1}$$

The first row holds births, the lower diagonal survival. The largest eigenvalue is the growth factor; its eigenvector the stable age mix.

## Compute

```ndsharp
var (w, V) = Eig(L);
var mix = Real(Column(V, 0));
mix = mix.Map(v => v / mix.Sum());
Console.WriteLine($"growth factor {w[0].Real:0.####}");
Console.WriteLine($"stable mix {Show(mix, "0.###")}");
```

```text
growth factor 1.1481
stable mix [0.53 0.277 0.193]
```

## Check

```ndsharp
Check(w[0].Real > 1.14 && w[0].Real < 1.16 && Abs(w[0].Imaginary) < 1e-9, "about 1.15");
var last = x[^1].Map(x[^2], (a, b) => a / b);
Check(last.All(r => Abs(r - w[0].Real) < 0.01), "the simulation settles to that factor");
Console.WriteLine("growing");
```

```text
growing
```

### Answer

Yes, by about 15 % a year once the age mix has settled.

## Limits

Constant rates: no limit of food or space.
