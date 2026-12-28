# 7.4 All solutions: one particular plus the null space

**Question.** Write **all** solutions of $Ax = (1,5,6)$ for the matrix of 7.3.

**You need:** 7.2, 7.3. **You get:** the complete solution.

## The picture

In two unknowns, $x + 2y = 4$:

```ndsharp
double[] t = Linspace(-4, 6);
NewFigure();
Plot(t, t.Map(x => -x / 2), Gray, 2, label: "x + 2y = 0, the null space");
Plot(t, t.Map(x => (4 - x) / 2), Blue, 2, label: "x + 2y = 4, all solutions");
Arrow([4.0, 0.0], Orange, label: "one particular solution");
Arrow(-2, 1, Black, x0: 4, y0: 0, label: "plus a null vector");
Grid(); AxisEqual(); XLim(-4, 6); YLim(-3, 4); Legend("upper right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$x = x_p + x_n, \qquad A x_p = b, \quad x_n \in N(A) \tag{1}$$

The solutions are the null space **shifted** by one solution. For $x_p$ set the free variables to zero.

## Compute

```ndsharp
double[,] A = Matrix([1, 2, 2, 2], [2, 4, 6, 8], [3, 6, 8, 10]);
double[] b = [1, 5, 6];
var e = Rref(FromColumns(Column(A, 0), Column(A, 1), Column(A, 2), Column(A, 3), b));
Console.WriteLine(Show(e.R));
var particular = new double[4];
for (int i = 0; i < e.Rank; i++) particular[e.Pivots[i]] = e.R[i, 4];
var N = NullSpace(A);
Console.WriteLine("particular: " + Show(particular, "0.##"));
Console.WriteLine("null space:\n" + Show(N));
```

```text
[ 1  2  0  -2   -2 ]
[ 0  0  1   2  1.5 ]
[ 0  0  0   0    0 ]
particular: [-2 0 1.5 0]
null space:
[ -2   2 ]
[  1   0 ]
[  0  -2 ]
[  0   1 ]
```

## Check

```ndsharp
Seed(8);
for (int k = 0; k < 100; k++)
{
    double s = Randn(), u = Randn();
    var x = particular.Map(Column(N, 0), (p, q) => p + s * q).Map(Column(N, 1), (p, q) => p + u * q);
    Check(Norm(Multiply(A, x).Map(b, (p, q) => p - q)) < 1e-10, "a solution");
}
Check(Norm(particular.Map(new double[] { -2, 0, 1.5, 0 }, (p, q) => p - q)) < 1e-12, "particular");
Console.WriteLine("100 random members all solve the system");
```

```text
100 random members all solve the system
```

### Answer

$x = (-2, 0, 1.5, 0) + s(-2,1,0,0) + u(2,0,-2,1)$.

## Limits

There are solutions only if $b_3 = b_1 + b_2$ here, because row 3 is row 1 plus row 2.

## Exercises

1. Is the particular solution unique?
2. When is the solution unique?

### Solutions

1. No: any solution can play the role.
2. When $N(A) = \{0\}$ and $b \in C(A)$.

## Summary

- Complete solution = one solution + the null space.
- The set is a flat, not necessarily through the origin.
