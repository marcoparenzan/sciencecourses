# 18.1 The inner product needs a conjugate

**Question.** What is the length of the vector $(1, i)$?

**You need:** 12.4, 1.4. **You get:** lengths and angles with complex entries.

## The picture

Each entry is an arrow in its own complex plane; the squared length adds their squared moduli.

```ndsharp
var I = Complex.ImaginaryOne;
NewFigure(9, 4.5);
Subplot(1, 2, 1); Circle(); Arrow(new Complex(1, 0), Blue); AxisEqual(); XLim(-1.3, 1.3); YLim(-1.3, 1.3); Title("first entry: 1");
Subplot(1, 2, 2); Circle(); Arrow(I, Orange); AxisEqual(); XLim(-1.3, 1.3); YLim(-1.3, 1.3); Title("second entry: i");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

Without conjugate, $1^2 + i^2 = 0$: a non-zero vector of length zero. The right product is

$$\langle u, v\rangle = \sum_k \bar u_k v_k, \qquad |v|^2 = \langle v, v\rangle = \sum_k |v_k|^2 \ge 0 \tag{1}$$

It satisfies $\langle u, v\rangle = \overline{\langle v, u\rangle}$. Here the conjugate is on the **first** vector.

## Compute

```ndsharp
Complex[] v = [1, I], w = [1, -I];
Console.WriteLine($"without conjugate: {Cx(v[0] * v[0] + v[1] * v[1])}");
Console.WriteLine($"<v, v> = {Cx(Inner(v, v))}, length {Norm(v):0.####}");
Console.WriteLine($"<v, w> = {Cx(Inner(v, w))}");
```

```text
without conjugate: 0
<v, v> = 2, length 1.4142
<v, w> = 0
```

## Check

```ndsharp
Check(Abs(Norm(v) - Sqrt(2)) < 1e-12, "sqrt 2");
Check(Inner(v, w) == Complex.Zero, "orthogonal");
Seed(6);
Complex[] a = [new(Randn(), Randn()), new(Randn(), Randn())], b = [new(Randn(), Randn()), new(Randn(), Randn())];
Check((Inner(a, b) - Complex.Conjugate(Inner(b, a))).Magnitude < 1e-12, "conjugate symmetry");
Console.WriteLine("length sqrt 2");
```

```text
length sqrt 2
```

### Answer

$\sqrt2$.

## Limits

Mathematics books often conjugate the second vector instead; physics conjugates the first, as here.

## Exercises

1. $\langle iv, v\rangle$?
2. Normalise $(3, 4i)$.

### Solutions

1. $-i|v|^2$.
2. $(0.6, 0.8i)$.

## Summary

- Conjugate one side, or lengths make no sense.
