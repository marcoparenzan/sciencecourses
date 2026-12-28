# 26.6 Mechanics and structures

**Question.** How far do three masses hanging on a chain of springs sag?

**You need:** 16.5, 16.6.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Displacements under load | stiffness matrix | solve, Cholesky (16.6) |
| Natural frequencies, resonance | stiffness and mass matrices | eigenvalues (16.9) |
| Stresses and principal directions | stress tensor | spectral theorem (16.2) |
| Finite elements | large sparse symmetric matrix | iterative solvers |
| Will it collapse? | null space of the stiffness | null space (7.2) |

## The picture

```ndsharp
double k = 100, g = 9.81;
double[,] K = Matrix([2 * k, -k, 0], [-k, 2 * k, -k], [0, -k, k]);
var u = Solve(K, [g, g, g]);
NewFigure(6, 6);
for (int i = 0; i < 3; i++)
{
    Plot([0, 1], [-(i + 1), -(i + 1) - u[i]], Gray, style: "--");
    Plot([0], [-(i + 1)], Gray, style: "o", markerSize: 9);
    Plot([1], [-(i + 1) - u[i]], Blue, style: "o", markerSize: 9);
}
Text(-0.1, -0.4, "no load"); Text(0.85, -0.4, "loaded");
XLim(-0.5, 1.5); YLim(-4, 0);
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

Force balance at each mass:

$$K u = f, \qquad K = k\begin{bmatrix}2&-1&0\\-1&2&-1\\0&-1&1\end{bmatrix} \tag{1}$$

## Compute

```ndsharp
Console.WriteLine($"displacements {Show(u, "0.####")} m");
Console.WriteLine($"eigenvalues of K {Show(EigSymmetric(K).Values, "0.##")}");
```

```text
displacements [0.2943 0.4905 0.5886] m
eigenvalues of K [324.7 155.5 19.81]
```

## Check

```ndsharp
Check(Abs(u[0] - 3 * g / k) < 1e-9 && Abs(u[1] - 5 * g / k) < 1e-9 && Abs(u[2] - 6 * g / k) < 1e-9, "3, 5, 6 times g/k");
Check(EigSymmetric(K).Values.All(v => v > 0), "stable: positive definite");
Console.WriteLine("the structure holds");
```

```text
the structure holds
```

### Answer

0.294, 0.491 and 0.589 m: the top spring carries three masses, the bottom one only one.

## Limits

Linear only while the springs stay within Hooke's law and displacements are small.
