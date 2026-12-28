# 8.4 Oblique grids in the plane

**Question.** With $b_1 = (1,0)$ and $b_2 = (1,1)$, what are the coordinates of $(3, 2)$? Are they the shadows on the two arrows?

**You need:** 1.5, 8.1. **You get:** how to read coordinates on a slanted grid.

## The picture

```ndsharp
double[,] B = Matrix([1, 1], [0, 1]);
double[] v = [3, 2];
double[] c = Solve(B, v);

NewFigure();
TransformedGrid(B, extent: 4, color: "#d0d0d0");
Arrow(Column(B, 0), Blue, label: "b1"); Arrow(Column(B, 1), Orange, label: "b2");
Arrow(v, Black, label: "v");
Plot([v[0], c[0]], [v[1], 0], Orange, 1.5, "--");
Plot([v[0], c[1]], [v[1], c[1]], Blue, 1.5, "--");
AxisEqual(); XLim(-1, 5); YLim(-1, 4); Legend("upper left");
ShowFigure();
Console.WriteLine("coordinates: " + Show(c, "0.##"));
```

![Figure 1](lesson.cs_images/cell-002-1.png)

```text
coordinates: [1 2]
```

To read a coordinate, go from the tip **parallel to the other arrow**, not at right angles.

## Equations

The rows $r_1, r_2$ of $B^{-1}$ read one coordinate each:

$$c_i = r_i \cdot v, \qquad r_i \cdot b_j = \begin{cases}1 & i = j\\0 & i\neq j\end{cases} \tag{1}$$

So $r_1$ is at right angles to $b_2$, and $r_2$ to $b_1$. They form the **dual basis**.

## Compute

```ndsharp
double[,] Bi = Inverse(B);
double[] r1 = Row(Bi, 0), r2 = Row(Bi, 1);
Console.WriteLine($"r1 = {Show(r1, "0.##")}, r2 = {Show(r2, "0.##")}");
Console.WriteLine($"r1.v = {Dot(r1, v)}, r2.v = {Dot(r2, v)}");
double shadow1 = Dot(v, Column(B, 0)) / Dot(Column(B, 0), Column(B, 0));
double shadow2 = Dot(v, Column(B, 1)) / Dot(Column(B, 1), Column(B, 1));
Console.WriteLine($"shadows: {shadow1:0.##}, {shadow2:0.##}");
```

```text
r1 = [1 -1], r2 = [0 1]
r1.v = 1, r2.v = 2
shadows: 3, 2.5
```

## Check

```ndsharp
var rebuilt = Column(B, 0).Map(Column(B, 1), (p, q) => c[0] * p + c[1] * q);
var fromShadows = Column(B, 0).Map(Column(B, 1), (p, q) => shadow1 * p + shadow2 * q);
Console.WriteLine($"with coordinates {Show(rebuilt, "0.##")}, with shadows {Show(fromShadows, "0.##")}");
Check(rebuilt.SequenceEqual(v), "coordinates rebuild v");
Check(Norm(fromShadows.Map(v, (p, q) => p - q)) > 1, "shadows do not");
```

```text
with coordinates [3 2], with shadows [5.5 2.5]
```

### Answer

The coordinates are $(1, 2)$. The shadows are 3 and 2.5: not the same, and they do not rebuild the arrow.

## Limits

Shadows and coordinates coincide when the basis arrows have length 1 and are at right angles (10.1). That is why such bases are loved.

## Exercises

1. Which vectors have first coordinate 0 in this basis?
2. What is the dual of the standard basis?

### Solutions

1. The multiples of $b_2$.
2. Itself.

## Summary

- Coordinates are read parallel to the other axis.
- The rows of $B^{-1}$ compute them.
- Only for orthonormal bases are they dot products with the basis itself.
