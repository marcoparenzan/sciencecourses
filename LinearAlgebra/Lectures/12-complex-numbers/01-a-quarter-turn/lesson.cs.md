# 12.1 A number that turns by a quarter

**Question.** Which movement of the plane, done twice, turns every arrow to its opposite?

**You need:** 2.3, 3.1. **You get:** the number $i$ as a movement.

## The picture

Multiplying by $-1$ turns an arrow by half a turn. Half of that movement is a quarter turn.

```ndsharp
double[,] J = Matrix([0, -1], [1, 0]);
double[] v = [2, 1];
var once = Multiply(J, v);
var twice = Multiply(J, once);
NewFigure(6, 6);
Arrow(v, Blue, "v"); Arrow(once, Orange, "J v"); Arrow(twice, Green, "J J v");
Circle(Norm(v));
AxisEqual(); XLim(-3, 3); YLim(-3, 3); Grid(); Legend();
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

The quarter turn counterclockwise is

$$J = \begin{bmatrix}0&-1\\1&0\end{bmatrix}, \qquad J^2 = -I \tag{1}$$

No real number $x$ has $x^2 = -1$. A *movement* does. We give it a name, $i$, with

$$i^2 = -1 \tag{2}$$

and we allow the numbers $a + bi$: stretch by $a$, plus a stretch by $b$ of the quarter turn.

## Compute

```ndsharp
Console.WriteLine("J J =\n" + Show(Multiply(J, J)));
var I = Complex.ImaginaryOne;
Console.WriteLine($"i * i = {Cx(I * I)}");
Console.WriteLine($"i * (2+i) = {Cx(I * new Complex(2, 1))}");
```

```text
J J =
[ -1   0 ]
[  0  -1 ]
i * i = -1
i * (2+i) = -1+2i
```

## Check

```ndsharp
var JJ = Multiply(J, J);
Check(JJ[0, 0] == -1 && JJ[1, 1] == -1 && JJ[0, 1] == 0 && JJ[1, 0] == 0, "J^2 = -I");
Check((I * new Complex(2, 1) - new Complex(once[0], once[1])).Magnitude < 1e-12, "i times is J times");
Console.WriteLine("multiplying by i is the quarter turn");
```

```text
multiplying by i is the quarter turn
```

### Answer

The quarter turn: $J^2 = -I$. The clockwise quarter turn does it too.

## Limits

$i$ is not on the number line, so $a + bi < c + di$ has no meaning.

## Exercises

1. What is $i^3$?
2. Which number is the clockwise quarter turn?

### Solutions

1. $-i$.
2. $-i$.

## Summary

- $i$ is the quarter turn; $i^2 = -1$ is two quarter turns.
- $a + bi$ is a movement: stretch, plus stretched quarter turn.
