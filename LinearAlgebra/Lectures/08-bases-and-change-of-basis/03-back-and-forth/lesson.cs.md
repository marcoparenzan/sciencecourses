# 8.3 Back and forth: B and its inverse

**Question.** Carla calls a point $(-4, 5)$. Get back Bruno's numbers without starting over.

**You need:** 3.6, 8.2. **You get:** how changes of basis invert and chain.

## The picture

| From | To | Matrix |
|---|---|---|
| Bruno | standard | $B$ |
| standard | Carla | $C^{-1}$ |
| Bruno | Carla | $C^{-1}B$ |
| Carla | Bruno | $B^{-1}C$ |

```ndsharp
double[,] B = Matrix([2, -1], [1, 1]);
double[,] C = Matrix([1, 1], [0, 1]);
double[,] toCarla = Multiply(Inverse(C), B);
double[,] toBruno = Multiply(Inverse(B), C);

NewFigure(9, 4.5);
Subplot(1, 2, 1); TransformedGrid(toCarla, extent: 3); Arrow(Column(toCarla, 0), Blue); Arrow(Column(toCarla, 1), Orange); AxisEqual(); XLim(-6, 6); YLim(-6, 6); Title("Bruno to Carla");
Subplot(1, 2, 2); TransformedGrid(toBruno, extent: 3); Arrow(Column(toBruno, 0), Blue); Arrow(Column(toBruno, 1), Orange); AxisEqual(); XLim(-6, 6); YLim(-6, 6); Title("Carla to Bruno");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$P_{B\leftarrow C} = (P_{C\leftarrow B})^{-1} \tag{1}$$
$$P_{A\leftarrow C} = P_{A\leftarrow B}\,P_{B\leftarrow C} \tag{2}$$

The inner letters of (2) cancel, which shows the right order.

## Compute

```ndsharp
Console.WriteLine("Bruno to Carla =\n" + Show(toCarla, "0.####"));
Console.WriteLine("Carla to Bruno =\n" + Show(toBruno, "0.####"));
double[] bruno = Multiply(toBruno, [-4, 5]);
Console.WriteLine("Bruno: " + Show(bruno, "0.####"));
```

```text
Bruno to Carla =
[ 1  -2 ]
[ 1   1 ]
Carla to Bruno =
[  0.3333  0.6667 ]
[ -0.3333  0.3333 ]
Bruno: [2 3]
```

## Check

```ndsharp
var product = Multiply(toBruno, toCarla);
Console.WriteLine(Show(product, "0.####"));
Check(Norm(bruno.Map(new double[] { 2, 3 }, (p, q) => p - q)) < 1e-12, "(2, 3)");
Check(product.Cast<double>().Zip(Identity(2).Cast<double>(), (p, q) => Abs(p - q)).Max() < 1e-12, "inverses");
```

```text
[ 1  0 ]
[ 0  1 ]
```

### Answer

Bruno's numbers are $(2, 3)$ again.

## Limits

Each inversion costs digits when a basis is nearly dependent. Orthonormal bases are the safe case: their inverse is the transpose (10.2).

## Exercises

1. Write $P_{E\leftarrow C}$ and $P_{C\leftarrow E}$.
2. Is (2) true when $A = C$?

### Solutions

1. $C$ and $C^{-1}$.
2. Yes: it gives $I$.

## Summary

- The way back is the inverse.
- Translations chain like products, letters cancelling.
