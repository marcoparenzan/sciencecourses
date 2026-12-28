# 16.9 Small vibrations and normal modes

**Question.** A heavy and a light mass on three springs: what are the frequencies?

**You need:** 15.8, 16.5. **You get:** the generalised problem $Kv = \omega^2 Mv$.

## The picture

```ndsharp
double[,] K = Matrix([2, -1], [-1, 2]);
double[] m = [4, 1];
var half = Matrix([1 / Sqrt(m[0]), 0], [0, 1 / Sqrt(m[1])]);
var (values, y) = EigSymmetric(Multiply(Multiply(half, K), half));
var v = Multiply(half, y);
NewFigure(8, 4);
for (int k = 0; k < 2; k++)
{
    Subplot(1, 2, k + 1);
    var shape = Column(v, k).Map(x => x / Column(v, k).Max(Math.Abs));
    Bar([1, 2], shape, color: k == 0 ? Orange : Blue);
    YLim(-1.1, 1.1); Title($"ω = {Sqrt(values[k]):0.###}");
}
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$M x'' = -Kx \;\Rightarrow\; Kv = \omega^2 M v \tag{1}$$

With $y = M^{1/2}v$ it becomes an ordinary symmetric problem $M^{-1/2}KM^{-1/2}y = \omega^2 y$. The modes are orthogonal **in the inner product of the masses**: $v_1^\mathsf{T}Mv_2 = 0$.

## Compute

```ndsharp
Console.WriteLine($"omega^2 = {Show(values, "0.####")}");
Console.WriteLine("shapes (columns):\n" + Show(v));
var M = Matrix([4, 0], [0, 1]);
Console.WriteLine($"v1^T M v2 = {Dot(Column(v, 0), Multiply(M, Column(v, 1))):0.##########}");
```

```text
omega^2 = [2.1514 0.3486]
shapes (columns):
[ -0.1449  0.4785 ]
[  0.9571  0.2898 ]
v1^T M v2 = 0
```

## Check

```ndsharp
for (int k = 0; k < 2; k++)
    Check(Norm(Multiply(K, Column(v, k)).Map(Multiply(M, Column(v, k)), (a, b) => a - values[k] * b)) < 1e-9, "K v = w^2 M v");
Check(Abs(Dot(Column(v, 0), Multiply(M, Column(v, 1)))) < 1e-9, "M-orthogonal");
Console.WriteLine("two modes");
```

```text
two modes
```

### Answer

$\omega^2 = (5 \pm \sqrt{13})/4$, so $\omega \approx 1.467$ (opposite) and $0.591$ (together).

## Limits

Small swings only; real springs stiffen and damping couples the modes.

## Exercises

1. Which mode moves mainly the light mass?
2. Both masses 1: the frequencies?

### Solutions

1. The fast one.
2. 1 and $\sqrt3$.

## Summary

- Mass and stiffness, both symmetric, give real frequencies and independent modes.
