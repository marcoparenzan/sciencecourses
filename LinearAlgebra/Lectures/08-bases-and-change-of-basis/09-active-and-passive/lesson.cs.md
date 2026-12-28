# 8.9 Active and passive: moving the arrow or moving the axes

**Question.** "Rotate by $30°$." The arrow $(2, 0)$ becomes $(1.732, 1)$ in one program and $(1.732, -1)$ in another. Who is wrong?

**You need:** 2.4, 8.1. **You get:** the two meanings of one rotation matrix.

## The picture

```ndsharp
double[,] R = Matrix([Cos(PI / 6), -Sin(PI / 6)], [Sin(PI / 6), Cos(PI / 6)]);
double[] v = [2, 0];
double[] active = Multiply(R, v);
double[] passive = Solve(R, v);

NewFigure(9, 4.5);
Subplot(1, 2, 1); TransformedGrid(Identity(2), extent: 2, color: "#d0d0d0"); Arrow(v, Gray); Arrow(active, Black); AxisEqual(); XLim(-3, 3); YLim(-3, 3); Title("the arrow turns");
Subplot(1, 2, 2); TransformedGrid(R, extent: 2, color: "#d0d0d0"); Arrow(Column(R, 0), Blue); Arrow(Column(R, 1), Orange); Arrow(v, Black); AxisEqual(); XLim(-3, 3); YLim(-3, 3); Title("the axes turn");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

**Active:** the arrow moves, the axes stay.

$$v' = R v \tag{1}$$

**Passive:** the arrow stays, the axes turn by $R$; the new coordinates are

$$[v]_R = R^{-1}v = R^\mathsf{T} v \tag{2}$$

Turning the axes one way looks, from the axes, like turning the arrow the other way.

## Compute

```ndsharp
Console.WriteLine("active:  " + Show(active, "0.###"));
Console.WriteLine("passive: " + Show(passive, "0.###"));
```

```text
active:  [1.732 1]
passive: [1.732 -1]
```

## Check

In the passive case the arrow itself is unchanged:

```ndsharp
Console.WriteLine("R times the new numbers: " + Show(Multiply(R, passive), "0.###"));
Check(Norm(Multiply(R, passive).Map(v, (p, q) => p - q)) < 1e-12, "same arrow");
Check(Abs(active[1] - 1) < 1e-12 && Abs(passive[1] + 1) < 1e-12, "opposite angles");
```

```text
R times the new numbers: [2 0]
```

### Answer

Neither: one turns the arrow, the other the axes. Always say which.

## Limits

The same ambiguity exists for every change of basis; it returns in quantum mechanics as the two "pictures" of time evolution (24.3).

## Exercises

1. The axes turn by $90°$. What are the new coordinates of $(1, 0)$?
2. When do active and passive agree?

### Solutions

1. $(0, -1)$.
2. When $R = R^{-1}$, for example a mirror or a half turn.

## Summary

- Active: $Rv$. Passive: $R^{-1}v$.
- One matrix, two stories.
