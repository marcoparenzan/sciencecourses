# 1.7 Three dimensions, then n

**Question.** In a cube of 100 dimensions, what is the angle between the main diagonal and an edge?

**You need:** 1.4, 1.5. **You get:** the same rules for lists of any length, and a first surprise of many dimensions.

## The picture

In three dimensions we can still see it:

```ndsharp
NewFigure(7, 6);
Space(1.2, 20, -65);
foreach (var (x, y) in new[] { (0, 0), (1, 0), (0, 1), (1, 1) })
{
    Plot3([x, x], [y, y], [0, 1], Gray, 1);
    Plot3([0, 1], [x, x], [y, y], Gray, 1);
    Plot3([x, x], [0, 1], [y, y], Gray, 1);
}
Arrow3([1, 1, 1], Black, label: "diagonal");
Arrow3([1, 0, 0], Blue, label: "edge");
Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

A vector of $\mathbb{R}^n$ is a list of $n$ numbers. Sum, scaling and dot product work component by component:

$$a \cdot b = \sum_{i=1}^{n} a_i b_i, \qquad \lVert a\rVert = \sqrt{a\cdot a} \tag{1}$$

The diagonal is $(1, 1, \dots, 1)$ and an edge $(1, 0, \dots, 0)$, so

$$\cos\theta = \frac{1}{\sqrt{n}} \tag{2}$$

## Compute

```ndsharp
double AngleInCube(int dim)
{
    var diagonal = Ones(dim);
    var edge = Zeros(dim); edge[0] = 1;
    return Degrees(Acos(Dot(diagonal, edge) / (Norm(diagonal) * Norm(edge))));
}
foreach (var dim in new[] { 2, 3, 10, 100, 10000 })
    Console.WriteLine($"n = {dim,6}: {AngleInCube(dim):0.##} degrees, diagonal length {Sqrt(dim):0.##}");
```

```text
n =      2: 45 degrees, diagonal length 1.41
n =      3: 54.74 degrees, diagonal length 1.73
n =     10: 71.57 degrees, diagonal length 3.16
n =    100: 84.26 degrees, diagonal length 10
n =  10000: 89.43 degrees, diagonal length 100
```

```ndsharp
double[] dims = Arange(1, 201);
NewFigure();
Plot(dims, dims.Map(k => AngleInCube((int)k)), Blue, 2);
Grid(); XLabel("dimension n"); YLabel("angle (degrees)"); Title("the diagonal turns away from every edge");
ShowFigure();
```

![Figure 2](lesson.cs_images/cell-005-1.png)

Random directions in many dimensions are nearly at right angles to each other:

```ndsharp
Seed(2);
foreach (var dim in new[] { 2, 10, 1000 })
{
    double total = 0;
    for (int i = 0; i < 200; i++)
    {
        var a = Randn(dim); var b = Randn(dim);
        total += Abs(Dot(a, b) / (Norm(a) * Norm(b)));
    }
    Console.WriteLine($"n = {dim,5}: mean |cos| = {total / 200:0.###}");
}
```

```text
n =     2: mean |cos| = 0.664
n =    10: mean |cos| = 0.266
n =  1000: mean |cos| = 0.025
```

## Check

```ndsharp
Check(Abs(AngleInCube(100) - Degrees(Acos(0.1))) < 1e-9, "formula (2)");
Console.WriteLine($"{Degrees(Acos(0.1)):0.##}");
```

```text
84.26
```

### Answer

About $84.26°$: in 100 dimensions the diagonal is almost at right angles to each edge.

## Limits

We cannot draw 100 dimensions. Pictures of 2 and 3 dimensions guide us, and the dot product tells when they mislead.

## Exercises

1. What is the length of the diagonal of a unit cube in 4 dimensions?
2. Are $(1,1,1,1)$ and $(1,-1,1,-1)$ at right angles?

### Solutions

1. $\sqrt4 = 2$.
2. Yes: $1 - 1 + 1 - 1 = 0$.

## Summary

- The rules of the plane hold for lists of any length.
- Length and angle are defined by the dot product.
- In many dimensions, nearly everything is nearly at right angles.
