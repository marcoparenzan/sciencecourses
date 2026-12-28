# 11.3 Three rules that fix the determinant

**Question.** Where does $ad - bc$ come from?

**You need:** 11.1, 11.2. **You get:** the determinant from three properties.

## The picture

Linearity in one column: parallelograms with a common side add their areas.

```ndsharp
double[] a = [3, 0], b = [1, 1.5], c = [0.5, 1];
NewFigure();
Polygon([0, a[0], a[0] + b[0], b[0]], [0, a[1], a[1] + b[1], b[1]], Blue, 0.3, "on a, b");
Polygon([b[0], a[0] + b[0], a[0] + b[0] + c[0], b[0] + c[0]], [b[1], b[1], b[1] + c[1], b[1] + c[1]], Orange, 0.3, "on a, c, stacked");
Arrow(a, Black); Arrow(b, Blue); Arrow(c[0], c[1], Orange, x0: b[0], y0: b[1]);
Arrow(b[0] + c[0], b[1] + c[1], Green, label: "b + c");
AxisEqual(); Grid(); Legend("upper left"); XLim(-1, 6); YLim(-0.5, 4);
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

1. $\det I = 1$.
2. Exchanging two rows changes the sign.
3. It is linear in each row separately.

From these, $(a, b) = a\,e_1 + b\,e_2$ and $(c,d) = c\,e_1 + d\,e_2$ expand into four terms; those with a repeated row vanish (by rule 2), and

$$\det = ad\cdot\det I + bc\cdot\det\begin{bmatrix}0&1\\1&0\end{bmatrix} = ad - bc \tag{1}$$

## Compute

```ndsharp
double D(double[] u, double[] v) => u[0] * v[1] - u[1] * v[0];
var sum = b.Map(c, (p, q) => p + q);
Console.WriteLine($"D(a, b) = {D(a, b)}, D(a, c) = {D(a, c)}, D(a, b + c) = {D(a, sum)}");
Console.WriteLine($"D(a, a) = {D(a, a)}");
```

```text
D(a, b) = 4.5, D(a, c) = 3, D(a, b + c) = 7.5
D(a, a) = 0
```

## Check

```ndsharp
Check(D(a, sum) == D(a, b) + D(a, c) && D(a, a) == 0 && D([1, 0], [0, 1]) == 1, "the three rules");
Console.WriteLine("rules hold");
```

```text
rules hold
```

### Answer

It is the only function of the rows with the three properties.

## Limits

Linear in **each row**, not in the matrix: $\det(A+B) \ne \det A + \det B$, and $\det(2A) = 2^n\det A$.

## Exercises

1. Why is the determinant zero with two equal rows?
2. Does adding a multiple of one row to another change it?

### Solutions

1. Exchanging them changes the sign and nothing else.
2. No: by linearity the extra term has two equal rows.

## Summary

- Normalised, alternating, linear in each row.
