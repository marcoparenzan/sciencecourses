# 15.12 The transfer function is an eigenvalue

**Question.** Push a linear system with a sinusoid and, after a while, the same sinusoid comes out, only scaled and shifted. Why the same shape?

**You need:** 13.10, 15.6. **You get:** the transfer function $H(s)$ as the eigenvalue of the system on $e^{st}$.

## The picture

The system starts at rest and receives $u = \cos 2t$. After a short transient its output lies on a sinusoid of the same frequency, smaller and late.

```ndsharp
var i = Complex.ImaginaryOne;
double[,] A = Matrix([0, 1], [-4, -5]);
double[] B = [0, 1], C = [2, 1];
// X = (sI - A)^-1 B
Complex[] State(Complex s, double[,] a, double[] b)
{
    var M = ToComplex(Scale(-1, a));
    for (var k = 0; k < b.Length; k++) M[k, k] += s;
    return Solve(M, ToComplex(b));
}
Complex H(Complex s, double[,] a, double[] b, double[] c) => State(s, a, b).Zip(c, (x, w) => w * x).Aggregate(Complex.Zero, (sum, z) => sum + z);
var t = Linspace(0, 8, 401);
var X = State(2 * i, A, B);
// from rest: x(t) = X e^st - e^At X
var y = t.Map(q =>
{
    var E = Expm(Scale(q, A));
    var re = Multiply(E, X.Map(z => z.Real)); var im = Multiply(E, X.Map(z => z.Imaginary));
    var wave = Complex.Exp(2 * i * q);
    return C[0] * (X[0] * wave - new Complex(re[0], im[0])).Real + C[1] * (X[1] * wave - new Complex(re[1], im[1])).Real;
});
var steady = t.Map(q => (H(2 * i, A, B, C) * Complex.Exp(2 * i * q)).Real);
NewFigure(8, 4);
Plot(t, t.Map(q => Cos(2 * q)), Gray, 1, label: "input cos 2t");
Plot(t, y, Blue, 2, label: "output from rest");
Plot(t, steady, Orange, 1.5, style: "--", label: "H(2i) e^2it");
XLabel("time"); YLim(-1.2, 1.8); Grid(); Legend("upper right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

Take $\dot x = Ax + Bu$, $y = Cx$, and the input $u = e^{st}$. Look for a state with the same shape, $x = X e^{st}$. The derivative only multiplies by $s$:

$$sX = AX + B \quad\Longrightarrow\quad X = (sI - A)^{-1}B \tag{1}$$

$$y = C X e^{st} = H(s)\, e^{st}, \qquad H(s) = C(sI - A)^{-1}B \tag{2}$$

The system takes $e^{st}$ and returns a multiple of it: $e^{st}$ is an **eigenfunction** (13.10) and the **transfer function** $H(s)$ is its eigenvalue.

From another initial state there is a transient, a combination of the modes (15.6):

$$x(t) = X e^{st} + e^{At}\big(x(0) - X\big) \tag{3}$$

With $s = i\omega$ and a real system, $\cos\omega t$ comes out as $|H(i\omega)|\cos(\omega t + \arg H(i\omega))$: the **frequency response**.

Two consequences. Two systems in series multiply their $H$, in parallel they add them. And if the state is written in another basis, $x = Tz$, then

$$CT\,(sI - T^{-1}AT)^{-1}\,T^{-1}B = C(sI - A)^{-1}B \tag{4}$$

$H$ does not depend on the coordinates chosen for the state (8.3).

## Compute

```ndsharp
var H1 = H(1, A, B, C);
var Hw = H(2 * i, A, B, C);
// two copies in series: the output of the first is the input of the second
double[,] A2 = Matrix([0, 1, 0, 0], [-4, -5, 0, 0], [0, 0, 0, 1], [2, 1, -4, -5]);
var series = H(1, A2, [0, 1, 0, 0], [0, 0, 2, 1]);
// another basis for the state
double[,] T = Matrix([1, 1], [0, 1]);
var Ti = Inverse(T);
var other = H(1, Multiply(Multiply(Ti, A), T), Multiply(Ti, B), [C[0] * T[0, 0] + C[1] * T[1, 0], C[0] * T[0, 1] + C[1] * T[1, 1]]);
Console.WriteLine($"H(1)  = {Cx(H1)}");
Console.WriteLine($"H(2i) = {Cx(Hw)}");
Console.WriteLine($"gain {Hw.Magnitude:0.####}, phase {Hw.Phase * 180 / PI:0.####} degrees");
Console.WriteLine($"two in series: H(1) = {Cx(series)}");
Console.WriteLine($"in another basis: H(1) = {Cx(other)}");
```

```text
H(1)  = 0.3
H(2i) = 0.2-0.2i
gain 0.2828, phase -45 degrees
two in series: H(1) = 0.09
in another basis: H(1) = 0.3
```

## Check

```ndsharp
Check((H1 - 3.0 / 10).Magnitude < 1e-12, "(s+2)/((s+1)(s+4)) at s = 1");
Check((series - H1 * H1).Magnitude < 1e-12, "series multiply");
Check((other - H1).Magnitude < 1e-12, "no coordinates");
Check(Abs(y[^1] - steady[^1]) < 1e-3, "the transient has gone");
Console.WriteLine("H(s) is the eigenvalue of the system on e^st");
```

```text
H(s) is the eigenvalue of the system on e^st
```

### Answer

Because $e^{st}$ is an eigenfunction of every linear system with constant coefficients. At $\omega = 2$ the output is $0.283$ times as large and $45°$ late.

## Limits

The steady output is reached only if the transient dies, that is if the eigenvalues of $A$ have negative real part. At a pole $sI - A$ has no inverse and (1) has no answer (15.13).

## Exercises

1. What comes out, after a while, for the constant input $u = 1$?
2. Two copies of the system in parallel: $H(1)$?

### Solutions

1. $H(0) = 2/4 = 0.5$.
2. $0.3 + 0.3 = 0.6$.

## Summary

- $e^{st}$ in, $H(s)e^{st}$ out: the transfer function is an eigenvalue.
