# 12.7 Polynomials and their roots

**Question.** Where are the roots of $z^3 - z^2 + z - 1$?

**You need:** 12.6. **You get:** why complex numbers make every polynomial split.

## The picture

```ndsharp
var r = Roots(1, -1, 1, -1);
NewFigure(6, 6);
Circle();
Plot(Real(r), Imag(r), Black, style: "o", markerSize: 9, label: "roots");
AxisEqual(); XLim(-1.6, 1.6); YLim(-1.6, 1.6); Grid(); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

**Fundamental theorem of algebra.** A polynomial of degree $n \ge 1$ has exactly $n$ complex roots, counted with multiplicity:

$$p(z) = c\,(z - z_1)(z - z_2)\cdots(z - z_n) \tag{1}$$

If the coefficients are real, $p(\bar z) = \overline{p(z)}$: roots come in **mirror pairs**. Here $z^3 - z^2 + z - 1 = (z-1)(z^2+1)$.

## Compute

```ndsharp
Console.WriteLine(Cx(r, "0.###"));
Console.WriteLine($"rebuilt coefficients: {Show(Poly(r), "0.###")}");
```

```text
[i  1  -i]
rebuilt coefficients: [1 -1 1 -1]
```

## Check

```ndsharp
foreach (var z in r) Check(PolyVal([1, -1, 1, -1], z).Magnitude < 1e-9, "root");
foreach (var z in new Complex[] { 1, Complex.ImaginaryOne, -Complex.ImaginaryOne }) Check(r.Any(x => (x - z).Magnitude < 1e-9), "1, i, -i");
Console.WriteLine("three roots");
```

```text
three roots
```

### Answer

At $1$, $i$ and $-i$.

## Limits

The theorem says the roots exist, not that a formula finds them: from degree 5 they are computed numerically, often as eigenvalues (13.2).

## Exercises

1. Roots of $z^2 - 2z + 2$?
2. Can a real cubic have no real root?

### Solutions

1. $1 \pm i$.
2. No: non-real roots come in pairs.

## Summary

- Degree $n$, $n$ roots.
- Real coefficients give conjugate pairs.
