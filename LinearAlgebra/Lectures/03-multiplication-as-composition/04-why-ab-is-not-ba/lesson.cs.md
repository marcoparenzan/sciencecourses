# 3.4 Why AB is not BA

**Question.** Turn by $90°$ and then mirror on the $x$ axis, or mirror first and then turn: is it the same?

**You need:** 2.3, 2.4, 3.1. **You get:** that order is part of a product, and how to see it.

## The picture

```ndsharp
double[,] R = Matrix([0, -1], [1, 0]);
double[,] F = Matrix([1, 0], [0, -1]);
double[] fx = [0, 1, 1, 0.4, 0.4, 0];
double[] fy = [0, 0, 0.4, 0.4, 2, 2];
void Shape(double[,] M, string color)
{
    var x = fx.Map(fy, (a, b) => M[0, 0] * a + M[0, 1] * b);
    var y = fx.Map(fy, (a, b) => M[1, 0] * a + M[1, 1] * b);
    Polygon(x, y, color, 0.6);
}
NewFigure(12, 4);
Subplot(1, 3, 1); Shape(Identity(2), Gray); AxisEqual(); XLim(-2.5, 2.5); YLim(-2.5, 2.5); Grid(); Title("start");
Subplot(1, 3, 2); Shape(Multiply(F, R), Blue); AxisEqual(); XLim(-2.5, 2.5); YLim(-2.5, 2.5); Grid(); Title("turn, then mirror (FR)");
Subplot(1, 3, 3); Shape(Multiply(R, F), Orange); AxisEqual(); XLim(-2.5, 2.5); YLim(-2.5, 2.5); Grid(); Title("mirror, then turn (RF)");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$AB \neq BA \quad \text{in general} \tag{1}$$

The **commutator** $[A, B] = AB - BA$ measures the difference; it is zero exactly when the two commute. It returns in quantum mechanics as the source of uncertainty (23.8).

## Compute

```ndsharp
var FR = Multiply(F, R);
var RF = Multiply(R, F);
Console.WriteLine("F R =\n" + Show(FR));
Console.WriteLine("R F =\n" + Show(RF));
```

```text
F R =
[  0  -1 ]
[ -1   0 ]
R F =
[ 0  1 ]
[ 1  0 ]
```

Some pairs do commute:

```ndsharp
double[,] Rotation(double d) => Matrix([Cos(Radians(d)), -Sin(Radians(d))], [Sin(Radians(d)), Cos(Radians(d))]);
var ab = Multiply(Rotation(20), Rotation(50));
var ba = Multiply(Rotation(50), Rotation(20));
Console.WriteLine(Show(ab));
Console.WriteLine(Show(ba));
```

```text
[  0.342  -0.9397 ]
[ 0.9397    0.342 ]
[  0.342  -0.9397 ]
[ 0.9397    0.342 ]
```

## Check

```ndsharp
Check(!FR.Cast<double>().SequenceEqual(RF.Cast<double>()), "F R differs from R F");
Check(ab.Cast<double>().Zip(ba.Cast<double>(), (p, q) => Abs(p - q)).Max() < 1e-12, "plane rotations commute");
Console.WriteLine($"det FR = {Det(FR)}, det RF = {Det(RF)}");
```

```text
det FR = -1, det RF = -1
```

### Answer

No. One gives the mirror on the line $y = -x$, the other the mirror on $y = x$.

## Limits

Equal determinants do not mean equal matrices: here both are $-1$.

## Exercises

1. Do two stretches along the axes commute?
2. Does every matrix commute with $2I$?

### Solutions

1. Yes: diagonal matrices commute.
2. Yes: scaling before or after is the same.

## Summary

- The order of a product is the order of the movements.
- Plane rotations commute, as do diagonal matrices; most pairs do not.
