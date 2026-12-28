# 8.10 Frames in 3D: camera, robot, aircraft

**Question.** A camera stands at $(1, 2, 0)$, turned by $90°$ about the vertical. Where, as the camera sees it, is an object at $(1, 5, 1)$?

**You need:** 2.8, 2.9, 8.9. **You get:** how to change frame: a new origin and a new basis.

## The picture

```ndsharp
double[,] R = Matrix([0, -1, 0], [1, 0, 0], [0, 0, 1]);
double[] centre = [1, 2, 0], p = [1, 5, 1];

NewFigure(7, 6);
Space(4, 30, -25);
Arrow3([1.5, 0, 0], Gray); Arrow3([0, 1.5, 0], Gray); Arrow3([0, 0, 1.5], Gray);
Arrow3(Column(R, 0).Map(v => 1.5 * v), Blue, from: centre, label: "camera x");
Arrow3(Column(R, 1).Map(v => 1.5 * v), Orange, from: centre, label: "camera y");
Arrow3(Column(R, 2).Map(v => 1.5 * v), Green, from: centre, label: "camera z");
Point3(p, Black, 60); Text3(p, "object");
Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

The columns of $R$ are the camera's axes written in the world, $c$ its position. A point with camera coordinates $q$ is at

$$p = R\,q + c \tag{1}$$

so

$$q = R^\mathsf{T}(p - c) \tag{2}$$

First move the origin, then change the basis. With homogeneous coordinates (2.9) both fit one 4×4 matrix.

## Compute

```ndsharp
double[] q = Multiply(Transpose(R), p.Map(centre, (a, b) => a - b));
Console.WriteLine("seen by the camera: " + Show(q, "0.##"));

double[,] pose = Matrix([0, -1, 0, 1], [1, 0, 0, 2], [0, 0, 1, 0], [0, 0, 0, 1]);
var h = Solve(pose, [1, 5, 1, 1]);
Console.WriteLine("with the 4 by 4 matrix: " + Show(h, "0.##"));
```

```text
seen by the camera: [3 0 1]
with the 4 by 4 matrix: [3 0 1 1]
```

## Check

```ndsharp
var back = Multiply(R, q).Map(centre, (a, b) => a + b);
Console.WriteLine("back in the world: " + Show(back, "0.##"));
Check(back.SequenceEqual(p), "the same point");
Check(Norm(q.Map(new double[] { 3, 0, 1 }, (a, b) => a - b)) < 1e-12, "(3, 0, 1)");
```

```text
back in the world: [1 5 1]
```

### Answer

At $(3, 0, 1)$ in the camera's frame: 3 along its $x$ axis, 1 up.

## Limits

Cameras name their axes in different ways (some look along $z$, some along $-z$). The formulas are the same; the meaning of the columns must be agreed.

## Exercises

1. Where does the camera see its own position?
2. What is the inverse of the pose $(R, c)$?

### Solutions

1. $(0,0,0)$.
2. The pose $(R^\mathsf{T}, -R^\mathsf{T}c)$.

## Summary

- A frame is an origin and a basis.
- World to frame: subtract the origin, multiply by $R^\mathsf{T}$.
