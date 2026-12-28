# 8.2 The change of basis matrix, and which way it goes

**Question.** Bruno uses $b_1 = (2,1)$, $b_2 = (-1,1)$. Carla uses $c_1 = (1,0)$, $c_2 = (1,1)$. Bruno calls a point $(2, 3)$. What does Carla call it?

**You need:** 8.1. **You get:** one matrix that translates from one basis to another.

## The picture

```ndsharp
double[,] B = Matrix([2, -1], [1, 1]);
double[,] C = Matrix([1, 1], [0, 1]);
double[] v = Multiply(B, [2, 3]);

NewFigure(9, 4.6);
Subplot(1, 2, 1); TransformedGrid(B, extent: 5, color: "#d0d0d0"); Arrow(Column(B, 0), Blue); Arrow(Column(B, 1), Orange); Arrow(v, Black); AxisEqual(); XLim(-5, 5); YLim(-1, 7); Title("Bruno's grid");
Subplot(1, 2, 2); TransformedGrid(C, extent: 7, color: "#d0d0d0"); Arrow(Column(C, 0), Blue); Arrow(Column(C, 1), Orange); Arrow(v, Black); AxisEqual(); XLim(-5, 5); YLim(-1, 7); Title("Carla's grid");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

One arrow, two grids.

## Equations

Both describe the same arrow:

$$v = B\,[v]_B = C\,[v]_C \tag{1}$$

so

$$[v]_C = \underbrace{C^{-1}B}_{P_{C \leftarrow B}}\,[v]_B \tag{2}$$

Read $P_{C\leftarrow B}$ from right to left: it takes Bruno's numbers and gives Carla's. **Its columns are Bruno's basis arrows written in Carla's coordinates.**

## Compute

```ndsharp
double[,] P = Multiply(Inverse(C), B);
Console.WriteLine("P =\n" + Show(P, "0.####"));
double[] carla = Multiply(P, [2, 3]);
Console.WriteLine("Carla: " + Show(carla, "0.####"));
```

```text
P =
[ 1  -2 ]
[ 1   1 ]
Carla: [-4 5]
```

## Check

```ndsharp
Console.WriteLine("Bruno's arrow: " + Show(v, "0.##") + ", Carla's arrow: " + Show(Multiply(C, carla), "0.##"));
for (int j = 0; j < 2; j++) Console.WriteLine($"b{j + 1} for Carla: {Show(Solve(C, Column(B, j)), "0.##")}");
Check(Norm(carla.Map(new double[] { -4, 5 }, (p, q) => p - q)) < 1e-12, "(-4, 5)");
Check(Norm(Multiply(C, carla).Map(v, (p, q) => p - q)) < 1e-12, "same arrow");
```

```text
Bruno's arrow: [1 5], Carla's arrow: [1 5]
b1 for Carla: [1 1]
b2 for Carla: [-2 1]
```

### Answer

Carla calls it $(-4, 5)$.

## Limits

The commonest mistake is using $P$ the wrong way round. Test on a basis arrow: $[b_1]_B = (1,0)$ must give $b_1$ in the new coordinates.

## Exercises

1. What is $P_{E \leftarrow B}$, where $E$ is the standard basis?
2. What is $P_{B\leftarrow B}$?

### Solutions

1. $B$.
2. $I$.

## Summary

- $P_{C \leftarrow B} = C^{-1}B$.
- Its columns are the old basis in new coordinates.
