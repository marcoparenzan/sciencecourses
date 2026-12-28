# 24.7 SU(2) and rotations of space

**Question.** What happens to a spin after a rotation by $360^\circ$?

**You need:** 24.3, 15.10. **You get:** the two-to-one link between $2\times2$ unitaries and rotations.

## The picture

```ndsharp
var t = Linspace(0, 720, 361);
NewFigure(8, 4.5);
Plot(t, t.Map(d => Cos(Radians(d) / 2)), Blue, 2, label: "spin amplitude: period 720°");
Plot(t, t.Map(d => Cos(Radians(d))), Orange, 2, label: "vector component: period 360°");
XLabel("angle, degrees"); Legend("lower left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

The rotation by $\theta$ about $n$ acts on spinors by

$$U = e^{-i\theta\, n\cdot\sigma/2} \tag{1}$$

and on the Bloch vector by the $3\times3$ rotation $R$ with $U(v\cdot\sigma)U^\dagger = (Rv)\cdot\sigma$. $U$ and $-U$ give the same $R$.

## Compute

```ndsharp
var I = Complex.ImaginaryOne;
var X = ComplexMatrix([0, 1], [1, 0]); var Y = ComplexMatrix([0, -I], [I, 0]); var Z = ComplexMatrix([1, 0], [0, -1]);
var sigma = new[] { X, Y, Z };
var n = new double[] { 1, 1, 1 }.Map(v => v / Sqrt(3));
var G = Add(Add(Scale(n[0], X), Scale(n[1], Y)), Scale(n[2], Z));
Complex[,] U(double theta) => Expm(Scale(-I * theta / 2, G));
double[,] R(Complex[,] u)
{
    var r = new double[3, 3];
    for (int j = 0; j < 3; j++)
    {
        var turned = Multiply(Multiply(u, sigma[j]), Adjoint(u));
        for (int i = 0; i < 3; i++) r[i, j] = Trace(Multiply(sigma[i], turned)).Real / 2;
    }
    return r;
}
Console.WriteLine("R for 120 degrees =\n" + Show(R(U(2 * PI / 3))));
Console.WriteLine("U(2 pi) =\n" + Show(U(2 * PI)));
```

```text
R for 120 degrees =
[ 0  0  1 ]
[ 1  0  0 ]
[ 0  1  0 ]
U(2 pi) =
[ -1   0 ]
[  0  -1 ]
```

## Check

```ndsharp
Check(U(2 * PI)[0, 0].Real < -0.999999, "-I after one turn");
Check((U(4 * PI)[0, 0] - 1).Magnitude < 1e-9, "I after two");
Check(Subtract(R(U(2 * PI / 3)), Matrix([0, 0, 1], [1, 0, 0], [0, 1, 0])).Cast<double>().All(v => Abs(v) < 1e-9), "axes permuted");
Console.WriteLine("two unitaries for each rotation");
```

```text
two unitaries for each rotation
```

### Answer

Its state vector changes sign; only after $720^\circ$ does it return.

## Limits

The sign is invisible on one isolated spin; it shows in interference with a part that was not rotated.

## Exercises

1. $U(\pi)$ about $z$?
2. $\det U$?

### Solutions

1. $-iZ$.
2. 1.

## Summary

- $2\times2$ unitaries of determinant 1 cover the rotations twice.
