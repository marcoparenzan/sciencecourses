# 4.9 Workshop: currents, mixtures and balances

**Question.** Three problems from three trades: two loops of a circuit, a mixture of acids, a weight on two ropes. What do they share?

**You need:** 4.6. **You get:** practice in writing $Ax = b$.

## The picture

A weight of 100 N hangs from two ropes, pulling at $150°$ and at $60°$. The three forces must add to zero:

```ndsharp
double[] u1 = [Cos(Radians(150)), Sin(Radians(150))];
double[] u2 = [Cos(Radians(60)), Sin(Radians(60))];
double[] up = [0, 100];
double[] T = Solve(FromColumns(u1, u2), up);

NewFigure();
Arrow(T[0] * u1[0], T[0] * u1[1], Blue, label: "rope 1");
Arrow(T[1] * u2[0], T[1] * u2[1], Orange, label: "rope 2");
Arrow(0, -100, Black, label: "weight");
AxisEqual(); Grid(); XLim(-110, 110); YLim(-110, 90); Legend("lower right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

**Ropes.** $T_1 u_1 + T_2 u_2 = (0, 100)$.

**Circuit.** Two loops share a resistor of $6\,\Omega$; the first also has $2\,\Omega$ and a 12 V source, the second $4\,\Omega$. Kirchhoff's voltage law around each loop:

$$\begin{bmatrix}8 & -6\\-6 & 10\end{bmatrix}\begin{bmatrix}i_1\\i_2\end{bmatrix} = \begin{bmatrix}12\\0\end{bmatrix} \tag{1}$$

**Mixture.** Make 6 litres at 20% from acids at 10% and 40%:

$$\begin{bmatrix}1&1\\0.1&0.4\end{bmatrix}\begin{bmatrix}x\\y\end{bmatrix} = \begin{bmatrix}6\\1.2\end{bmatrix} \tag{2}$$

## Compute

```ndsharp
var current = Solve(Matrix([8, -6], [-6, 10]), [12, 0]);
var litres = Solve(Matrix([1, 1], [0.1, 0.4]), [6, 1.2]);
Console.WriteLine("tensions (N):  " + Show(T, "0.##"));
Console.WriteLine("currents (A):  " + Show(current, "0.####"));
Console.WriteLine("litres:        " + Show(litres, "0.##"));
```

```text
tensions (N):  [50 86.6]
currents (A):  [2.7273 1.6364]
litres:        [4 2]
```

## Check

Each answer against a physical balance:

```ndsharp
double source = 12 * current[0];
double heat = 2 * current[0] * current[0] + 4 * current[1] * current[1] + 6 * Pow(current[0] - current[1], 2);
Console.WriteLine($"power given {source:0.####} W, turned into heat {heat:0.####} W");
Check(Abs(source - heat) < 1e-9, "energy");
Check(Abs(T[0] - 50) < 1e-9 && Abs(T[1] - 50 * Sqrt(3)) < 1e-9, "tensions");
Check(Abs(0.1 * litres[0] + 0.4 * litres[1] - 0.2 * 6) < 1e-12, "acid");
```

```text
power given 32.7273 W, turned into heat 32.7273 W
```

### Answer

They are the same problem: two unknowns that add, each in its own proportion, to a known total.

## Limits

Linearity is an assumption of each model: ideal resistors, volumes that add, ropes that do not stretch.

## Exercises

1. Make 10 litres at 30% from the same acids.
2. Why is the matrix of the circuit symmetric?

### Solutions

1. $x + y = 10$, $0.1x + 0.4y = 3$: $y = 20/3$, $x = 10/3$.
2. The shared resistor couples loop 1 to 2 exactly as 2 to 1.

## Summary

- Name the unknowns, write one balance for each, read off $A$ and $b$.
- Check the result against a law that was not used.
