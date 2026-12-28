# 2.4 Rotations

**Question.** A clock hand reaches from the centre to $(2, 0)$. Where is its tip after a turn of $60°$ counterclockwise?

**You need:** 2.1, sine and cosine. **You get:** the rotation matrix, derived by reading its columns.

## The picture

```ndsharp
double[,] Rotation(double deg) => Matrix([Cos(Radians(deg)), -Sin(Radians(deg))], [Sin(Radians(deg)), Cos(Radians(deg))]);

NewFigure(9, 4.5);
Subplot(1, 2, 1); TransformedGrid(Identity(2)); Arrow([1.0, 0.0], Blue); Arrow([0.0, 1.0], Orange); AxisEqual(); XLim(-4.5, 4.5); YLim(-4.5, 4.5); Title("before");
Subplot(1, 2, 2); TransformedGrid(Rotation(30)); Arrow(Column(Rotation(30), 0), Blue); Arrow(Column(Rotation(30), 1), Orange); AxisEqual(); XLim(-4.5, 4.5); YLim(-4.5, 4.5); Title("turned by 30 degrees");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

The grid turns as a rigid body: squares stay squares of the same size.

## Equations

Turn the basis arrows by $\theta$: $e_1$ lands on $(\cos\theta, \sin\theta)$ and $e_2$ on $(-\sin\theta, \cos\theta)$. These are the columns:

$$R(\theta) = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix} \tag{1}$$

Turning by $\alpha$ and then by $\beta$ is turning by $\alpha + \beta$. Turning back is $R(-\theta)$, the transpose of $R(\theta)$.

## Compute

```ndsharp
double[] tip = Multiply(Rotation(60), [2, 0]);
Console.WriteLine("tip: " + Show(tip, "0.####"));

NewFigure();
double[] t = Linspace(0, 2 * PI, 200);
Plot(t.Map(s => 2 * Cos(s)), t.Map(s => 2 * Sin(s)), Gray, 0.8);
for (int deg = 0; deg < 360; deg += 30) Arrow(Multiply(Rotation(deg), [2, 0]), "#cccccc", width: 1);
Arrow([2.0, 0.0], Blue, label: "start");
Arrow(tip, Orange, label: "after 60 degrees");
AxisEqual(); Legend("lower left");
ShowFigure();
```

```text
tip: [1 1.7321]
```

![Figure 2](lesson.cs_images/cell-004-1.png)

## Check

Length is kept, the angle is the one asked, and $R^\mathsf{T} R = I$:

```ndsharp
var R = Rotation(60);
Console.WriteLine($"length {Norm(tip):0.####}, angle {Degrees(Atan2(tip[1], tip[0])):0.####}");
Console.WriteLine(Show(Multiply(Transpose(R), R)));
Check(Abs(tip[0] - 1) < 1e-12 && Abs(tip[1] - Sqrt(3)) < 1e-12, "(1, sqrt 3)");
```

```text
length 2, angle 60
[ 1  0 ]
[ 0  1 ]
```

### Answer

At $(1, \sqrt3) \approx (1, 1.732)$.

## Limits

A rotation of the plane turns about the origin. In space the axis matters and the order of two turns does too (2.8).

## Exercises

1. Turn $(4, 3)$ by $90°$.
2. What is $R(180°)$?

### Solutions

1. $(-3, 4)$.
2. $-I$: every arrow is reversed.

## Summary

- The columns of $R(\theta)$ are the turned basis arrows.
- Rotations keep lengths, angles and orientation.
- $R(\theta)^{-1} = R(\theta)^\mathsf{T} = R(-\theta)$.
