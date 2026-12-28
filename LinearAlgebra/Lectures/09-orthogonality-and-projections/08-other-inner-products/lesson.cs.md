# 9.8 Inner products other than the dot product

**Question.** Can $(2,1)$ and $(2,-1)$ be "at right angles"?

**You need:** 1.5, 6.1. **You get:** that angle and length are a choice.

## The picture

With the product $\langle u, v\rangle = u_1v_1 + 4u_2v_2$ the unit "circle" is an ellipse:

```ndsharp
double[] t = Linspace(0, 2 * PI, 200);
NewFigure();
Plot(t.Map(Cos), t.Map(s => Sin(s) / 2), Blue, 2, label: "length 1");
Arrow([2.0, 1.0], Orange, label: "(2, 1)"); Arrow([2.0, -1.0], Green, label: "(2, -1)");
Grid(); AxisEqual(); XLim(-1.5, 3); YLim(-1.5, 1.5); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

An **inner product** is linear in each entry, symmetric, and positive: $\langle v, v\rangle > 0$ for $v \ne 0$. In $\mathbb{R}^n$ each one is

$$\langle u, v\rangle = u^\mathsf{T} M v \tag{1}$$

with $M$ symmetric positive definite (16.5). For functions, an integral:

$$\langle f, g\rangle = \int_a^b f(x)\,g(x)\,dx \tag{2}$$

## Compute

```ndsharp
double[,] M = Matrix([1, 0], [0, 4]);
double Product(double[] u, double[] v) => Dot(u, Multiply(M, v));
Console.WriteLine($"<(2,1),(2,-1)> = {Product([2, 1], [2, -1])}, dot = {Dot([2, 1], [2, -1])}");
double sc = Integral(x => Sin(x) * Cos(x), 0, 2 * PI);
Console.WriteLine($"<sin, cos> = {sc:0.##E+0}, <sin, sin> = {Integral(x => Sin(x) * Sin(x), 0, 2 * PI):0.####}");
```

```text
<(2,1),(2,-1)> = 0, dot = 3
<sin, cos> = 8.33E-17, <sin, sin> = 3.1416
```

## Check

```ndsharp
Check(Product([2, 1], [2, -1]) == 0 && Abs(sc) < 1e-10, "orthogonal");
Console.WriteLine("orthogonal in their own products");
```

```text
orthogonal in their own products
```

### Answer

Yes, in the product $u_1v_1 + 4u_2v_2$, though not in the ordinary one.

## Limits

In relativity one uses a product that is not positive; it is not an inner product in this sense.

## Exercises

1. What is the length of $(0,1)$ in the product above?
2. Is $u_1v_1 - u_2v_2$ an inner product?

### Solutions

1. 2.
2. No: $(0,1)$ would have negative square length.

## Summary

- Choose an inner product and you have lengths, angles and projections.
- Functions have them too: the door to Fourier (19.1).
