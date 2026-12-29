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

```python
# Helpers of this lesson
import numpy as np
import matplotlib.pyplot as plt
BLUE, ORANGE, GREEN, GRAY, BLACK = '#2a78d6', '#eb6834', '#1b9e5a', '#8c8c8c', '#000000'
def check(condition, what):
    if not condition:
        raise AssertionError('check failed: ' + what)
def num(x, digits=4):
    """A number with at most this many decimals."""
    text = f'{float(x) + 0.0:.{digits}f}'
    if '.' in text:
        text = text.rstrip('0').rstrip('.')
    return '0' if text == '-0' else text
```

```python
from circuits import schematic

schematic([
    'vsource 0,3 0,0 @left 10V',
    'resistor 0,3 4,3 R1',
    'resistor 4,3 4,0 @left R2',
    'resistor 4,3 8,3 R3',
    'resistor 8,3 8,0 @left R4',
    'wire 8,0 0,0',
    'text 0,3.5 a', 'text 4,3.5 b', 'text 8,3.5 c',
], 'Ladder')
```

![Figure 1](lesson.py_images/cell-003-1.svg)

## Equations

Kirchhoff's current law at each unknown node, with conductances $g = 1/R$ in mS:

$$\begin{bmatrix}g_1+g_2+g_3 & -g_3\\ -g_3 & g_3+g_4\end{bmatrix}\begin{bmatrix}V_b\\V_c\end{bmatrix} = \begin{bmatrix}g_1\cdot 10\\0\end{bmatrix} \tag{1}$$

The matrix is symmetric and positive definite (16.5).

## Compute

```python
from circuits import circuit_dc
G = np.array([[1 + 0.5 + 1, -1], [-1, 1 + 1]])
v = np.linalg.solve(G, np.array([10, 0]))
print(f'by the matrix:      Vb = {num(v[0], 3)}, Vc = {num(v[1], 3)}')
circuit = circuit_dc(['V1 a 0 10', 'R1 a b 1k', 'R2 b 0 2k', 'R3 b c 1k', 'R4 c 0 1k'])
print(f"by the simulator:   Vb = {num(circuit.v['b'], 3)}, Vc = {num(circuit.v['c'], 3)}")
```

```text
by the matrix:      Vb = 5, Vc = 2.5
by the simulator:   Vb = 5, Vc = 2.5
```

## Check

```python
check(abs(v[0] - 5) < 1e-9 and abs(v[1] - 2.5) < 1e-9, '5 and 2.5')
check(abs(circuit.v['b'] - v[0]) < 1e-6 and abs(circuit.v['c'] - v[1]) < 1e-6, 'the simulator agrees')
print('two equations, two voltages')
```

```text
two equations, two voltages
```

### Answer

$V_b = 5$ V and $V_c = 2.5$ V.

## Limits

Diodes and transistors are not linear: a simulator solves a linear system again and again. The electronics course, next to this one, goes into the circuits.
