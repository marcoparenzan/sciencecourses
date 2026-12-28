# 26.1 Electronics

**Question.** What are the voltages at nodes b and c of a ladder of four resistors fed with 10 V?

**You need:** 4.1, 5.3.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| DC node voltages | conductance matrix | solve (5.3) |
| AC circuits, filters | complex conductance matrix | complex solve (12.9) |
| Transients of RLC circuits | state matrix | exponential (15.6) |
| Resonant frequencies | state matrix | eigenvalues (13.2) |
| Kirchhoff's laws on a network | incidence matrix | four subspaces (7.6) |

## The picture

```ndsharp
Schematic("Ladder",
    "vsource 0,3 0,0 @left 10V",
    "resistor 0,3 4,3 R1",
    "resistor 4,3 4,0 @left R2",
    "resistor 4,3 8,3 R3",
    "resistor 8,3 8,0 @left R4",
    "wire 8,0 0,0",
    "text 0,3.5 a", "text 4,3.5 b", "text 8,3.5 c");
```

![Figure 1](lesson.cs_images/cell-002-1.svg)

## Equations

Kirchhoff's current law at each unknown node, with conductances $g = 1/R$ in mS:

$$\begin{bmatrix}g_1+g_2+g_3 & -g_3\\ -g_3 & g_3+g_4\end{bmatrix}\begin{bmatrix}V_b\\V_c\end{bmatrix} = \begin{bmatrix}g_1\cdot 10\\0\end{bmatrix} \tag{1}$$

The matrix is symmetric and positive definite (16.5).

## Compute

```ndsharp
double[,] G = Matrix([1 + 0.5 + 1, -1], [-1, 1 + 1]);
var v = Solve(G, [10, 0]);
Console.WriteLine($"by the matrix:      Vb = {v[0]:0.###}, Vc = {v[1]:0.###}");
var circuit = CircuitDc("V1 a 0 10", "R1 a b 1k", "R2 b 0 2k", "R3 b c 1k", "R4 c 0 1k");
Console.WriteLine($"by the simulator:   Vb = {circuit.NodeVoltages["b"]:0.###}, Vc = {circuit.NodeVoltages["c"]:0.###}");
```

```text
by the matrix:      Vb = 5, Vc = 2.5
by the simulator:   Vb = 5, Vc = 2.5
```

## Check

```ndsharp
Check(Abs(v[0] - 5) < 1e-9 && Abs(v[1] - 2.5) < 1e-9, "5 and 2.5");
Check(Abs(circuit.NodeVoltages["b"] - v[0]) < 1e-6 && Abs(circuit.NodeVoltages["c"] - v[1]) < 1e-6, "the simulator agrees");
Console.WriteLine("two equations, two voltages");
```

```text
two equations, two voltages
```

### Answer

$V_b = 5$ V and $V_c = 2.5$ V.

## Limits

Diodes and transistors are not linear: a simulator solves a linear system again and again. The electronics course, next to this one, goes into the circuits.
