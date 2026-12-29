# 15.13 Zeros are eigenvalues too

**Question.** Can a system move, pushed by an input, while its output stays exactly zero?

**You need:** 15.12, 7.6. **You get:** zeros as the places where a block matrix loses rank, and poles that cancel.

## The picture

The system of 15.12, the input $u = -2e^{-2t}$ and the initial state $(1, -2)$. The state and the input move; the output does not. Here $x_2$ (thick) and $u$ (dotted) are the same curve.

```ndsharp
var t = Linspace(0, 3, 151);
double[,] M = Matrix([0, 1, 0], [-4, -5, 1], [0, 0, -2]);
double[] z0 = [1, -2, -2], C = [2, 1];
var path = t.Map(s => Multiply(Expm(Scale(s, M)), z0));
NewFigure(8, 4);
Plot(t, path.Select(z => z[0]).ToArray(), Blue, 2, label: "x1");
Plot(t, path.Select(z => z[1]).ToArray(), Orange, 5, label: "x2");
Plot(t, path.Select(z => z[2]).ToArray(), Green, 2, style: ":", label: "u");
Plot(t, path.Select(z => C[0] * z[0] + C[1] * z[1]).ToArray(), Black, style: "--", label: "y");
XLabel("time"); Grid(); Legend("lower right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

A **zero** is an $s_0$ for which an input $u e^{s_0 t}$ and a state $x e^{s_0 t}$, not both zero, give $y = 0$. Put them in $\dot x = Ax + Bu$, $y = Cx + Du$:

$$R(s_0)\begin{bmatrix}x\\u\end{bmatrix} = 0, \qquad R(s) = \begin{bmatrix}sI - A & -B\\ C & D\end{bmatrix} \tag{1}$$

$R(s)$ is **Rosenbrock's system matrix**: a zero is where it loses rank, so it has a null space (7.6). Written $Mv = sNv$, with $M = \begin{bmatrix}A&B\\C&D\end{bmatrix}$ and $N = \begin{bmatrix}I&0\\0&0\end{bmatrix}$, it is an eigenvalue problem with a second matrix on the right.

With one input and one output and $D \neq 0$, solve $0 = Cx + Du$ for $u$: the zeros are the eigenvalues of

$$A - B D^{-1} C \tag{2}$$

## Compute

```ndsharp
double[,] A = Matrix([0, 1], [-4, -5]);
double[] B = [0, 1];
double[,] R(double s) => Matrix([s, -1, 0], [4, s + 5, -1], [2, 1, 0]);
var y = path.Select(z => C[0] * z[0] + C[1] * z[1]).Max(v => Abs(v));
Console.WriteLine($"det R(0)  = {Det(R(0)):0.####}");
Console.WriteLine($"det R(-2) = {Abs(Det(R(-2))):0.####}");
Console.WriteLine($"output stays at zero: {y < 1e-12}");
// the same system with D = 1
var withD = Eig(Matrix([0, 1], [-6, -6])).Values.Select(z => z.Real).OrderByDescending(z => z).ToArray();
Console.WriteLine($"zeros with D = 1: {Show(withD, "0.####")}");
// another output, C = [1 1]: one pole disappears
var other = Dot([1, 1], Multiply(Inverse(Matrix([1, -1], [4, 6])), B));
Console.WriteLine($"C = [1 1]: C v1 = {Dot([1, 1], [1, -1]):0.####}, H(1) = {other:0.####}");
```

```text
det R(0)  = 2
det R(-2) = 0
output stays at zero: True
zeros with D = 1: [-1.2679 -4.7321]
C = [1 1]: C v1 = 0, H(1) = 0.2
```

## Check

```ndsharp
Check(Abs(Det(R(-2))) < 1e-12 && y < 1e-12, "s = -2 is a zero");
Check(withD.Map(s => Abs(s * s + 6 * s + 6)).Max() < 1e-10, "zeros of s^2 + 6s + 6");
Check(Abs(other - 1.0 / 5) < 1e-12, "H(s) = 1/(s+4)");
Console.WriteLine("zeros are where the block matrix loses rank");
```

```text
zeros are where the block matrix loses rank
```

### Answer

Yes: at a zero. Here $s_0 = -2$, with the input and the state in the null space of $R(-2)$.

With $C = \begin{bmatrix}1&1\end{bmatrix}$ the zero sits at $-1$, on a pole. The eigenvector $v_1 = (1,-1)$ has $Cv_1 = 0$: the output cannot see that mode, and $H(s) = 1/(s+4)$ has one pole although $A$ has two eigenvalues.

## Limits

Poles depend only on $A$; zeros depend on $A$, $B$, $C$ and $D$. The poles of $H$ are all the eigenvalues of $A$ only when every mode is reached by the input and seen by the output (a **minimal** system).

## Exercises

1. Which $u$ and $x$ go with the zero if the input is twice as large?
2. Zeros when $D = 0$, $C = \begin{bmatrix}1&0\end{bmatrix}$?

### Solutions

1. Twice the state: the null space is a line.
2. None: $\det R(s) = 1$ for every $s$.

## Summary

- Zeros are where $R(s)$ loses rank: an input that the output does not show.
