# 3.2 Laplace on a grid: relaxation

**Question.** When the shape is not simple, how is the potential computed?

**You need:** 2.5. **You get:** a numerical method for any boundary.

## The idea

Where there is no charge $\nabla^2V=0$. On a square grid the second differences give

$$V_{i,j} = \tfrac14\left(V_{i+1,j}+V_{i-1,j}+V_{i,j+1}+V_{i,j-1}\right) \tag{1}$$

Each point is the average of its neighbours. Start from any guess and replace each value by the average, over and over. **Over-relaxation** moves by $\omega$ times the correction, $1<\omega<2$, and is much faster.

An average is never above the largest neighbour: $V$ has no maximum or minimum inside.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`BoundaryValues.RelaxBox(n, bottom, top, left, right, tolerance, omega)` solves a square box and returns the grid and the number of sweeps; `Relax` takes any grid with fixed cells.

```ndsharp
using MathemaSharp.Geometry;
using MathemaSharp.Electromagnetics;

// Short names for what every lesson uses. The equations themselves are in MathemaSharp.Electromagnetics.
static readonly double C0 = EmConstants<double>.C, Eps0 = EmConstants<double>.Epsilon0, Mu0 = EmConstants<double>.Mu0;
static readonly double Qe = EmConstants<double>.ElementaryCharge, Me = EmConstants<double>.ElectronMass, Mp = EmConstants<double>.ProtonMass;
static readonly double K = EmConstants<double>.Coulomb;
static Vector3<double> V(double x, double y, double z = 0) => new(x, y, z);
static double Dot(Vector3<double> a, Vector3<double> b) => Vector3<double>.Dot(a, b);
static Vector3<double> Cross(Vector3<double> a, Vector3<double> b) => Vector3<double>.Cross(a, b);

// Drawing. Arrows of the same length on a grid of the plane z = 0: the direction of the field.
void Arrows(Func<Vector3<double>, Vector3<double>> F, double half, int count = 13, string color = "#8c8c8c")
{
    double step = 2 * half / (count - 1);
    for (int i = 0; i < count; i++)
        for (int j = 0; j < count; j++)
        {
            double x = -half + i * step, y = -half + j * step;
            var f = F(V(x, y));
            double size = Math.Sqrt(f.X * f.X + f.Y * f.Y);
            if (!double.IsFinite(size) || size == 0) continue;
            double a = 0.75 * step / size;
            Arrow(a * f.X, a * f.Y, color, x - a * f.X / 2, y - a * f.Y / 2, width: 1);
        }
}
void FieldLine(Func<Vector3<double>, Vector3<double>> F, double x, double y, double half, string color = "#2a78d6", double sense = 1)
{
    var line = FieldLines.Trace(F, x, y, half, sense * half / 150);
    Plot(line.X, line.Y, color, 1.2);
}
void Dot2(double x, double y, string color = "#eb6834") => Polygon(
    Linspace(0, 2 * Math.PI, 25).Select(t => x + 0.07 * Math.Cos(t)).ToArray(),
    Linspace(0, 2 * Math.PI, 25).Select(t => y + 0.07 * Math.Sin(t)).ToArray(), color, 1);
void Frame(double half) { XLim(-half, half); YLim(-half, half); AxisEqual(); }
```

## The picture

A square box with the top at 100 V and the other sides grounded.

```ndsharp
var (v, sweeps) = BoundaryValues.RelaxBox(41, 0.0, 100.0, 0.0, 0.0, 1e-8, 1.85);
var grid = Linspace(0, 1, 41);
var z = Enumerable.Range(0, 41).Select(i => Enumerable.Range(0, 41).Select(j => v[i, j]).ToArray()).ToArray();
NewFigure(6, 6);
Contour(grid, grid, z, [10, 20, 30, 40, 50, 60, 70, 80, 90], "#2a78d6");
AxisEqual(); Title("equipotentials");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

The speed of the two methods, and the value at the centre. By symmetry it is 25 V: four such problems add to a box at 100 V everywhere.

```ndsharp
foreach (var omega in new[] { 1.0, 1.5, 1.85 })
    Console.WriteLine($"omega = {omega}: {BoundaryValues.RelaxBox(41, 0.0, 100.0, 0.0, 0.0, 1e-8, omega).Sweeps} sweeps");
Console.WriteLine($"centre {v[20, 20]:0.000} V");
Check(Math.Abs(v[20, 20] - 25) < 1e-4, "a quarter");
```

```text
omega = 1: 2769 sweeps
omega = 1.5: 958 sweeps
omega = 1.85: 183 sweeps
centre 25.000 V
```

### Answer

Put the potential on a grid and average until nothing changes. Any boundary can be handled, and over-relaxation saves most of the work.

## Limits

The error of (1) falls as the square of the grid step; at sharp corners it falls more slowly, because the field there is singular. An open region needs an artificial boundary.

## Exercises

1. Can a charge be held in stable equilibrium by electrostatic forces alone?
2. How would a charge density enter (1)?

### Solutions

1. No: $V$ has no minimum in empty space.
2. Add $\rho h^2/4\varepsilon_0$ to the average.

## Summary

- In empty space each value is the average of its neighbours.
- Relaxation solves Laplace for any boundary.
