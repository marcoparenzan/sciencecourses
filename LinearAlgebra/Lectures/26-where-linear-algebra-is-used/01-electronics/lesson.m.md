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

```matlab
% Helpers of this lesson
function check(condition, what)
  if ~condition, error('check failed: %s', what); end
end

% A number with at most this many decimals.
function s = num(x, digits)
  if nargin < 2, digits = 4; end
  s = sprintf('%.*f', digits, x * (1 + 4 * eps));     % ties go away from zero, as in the C# lessons
  if any(s == '.'), s = regexprep(s, '\.?0+$', ''); end
  if strcmp(s, '-0'), s = '0'; end
end
```

```matlab
schematic({
  'vsource 0,3 0,0 @left 10V'
  'resistor 0,3 4,3 R1'
  'resistor 4,3 4,0 @left R2'
  'resistor 4,3 8,3 R3'
  'resistor 8,3 8,0 @left R4'
  'wire 8,0 0,0'
  'text 0,3.5 a'
  'text 4,3.5 b'
  'text 8,3.5 c'
}, 'Ladder')
```

![Figure 1](lesson.m_images/cell-003-1.svg)

## Equations

Kirchhoff's current law at each unknown node, with conductances $g = 1/R$ in mS:

$$\begin{bmatrix}g_1+g_2+g_3 & -g_3\\ -g_3 & g_3+g_4\end{bmatrix}\begin{bmatrix}V_b\\V_c\end{bmatrix} = \begin{bmatrix}g_1\cdot 10\\0\end{bmatrix} \tag{1}$$

The matrix is symmetric and positive definite (16.5).

## Compute

```matlab
G = [1 + 0.5 + 1, -1; -1, 1 + 1];
v = G \ [10; 0];
fprintf('by the matrix:      Vb = %s, Vc = %s\n', num(v(1), 3), num(v(2), 3))
r = circuit_dc({'V1 a 0 10', 'R1 a b 1k', 'R2 b 0 2k', 'R3 b c 1k', 'R4 c 0 1k'});
vb = r.v(strcmp('b', r.nodes)); vc = r.v(strcmp('c', r.nodes));
fprintf('by the simulator:   Vb = %s, Vc = %s\n', num(vb, 3), num(vc, 3))
```

```text
by the matrix:      Vb = 5, Vc = 2.5
by the simulator:   Vb = 5, Vc = 2.5
```

## Check

```matlab
check(abs(v(1) - 5) < 1e-9 && abs(v(2) - 2.5) < 1e-9, '5 and 2.5')
check(abs(vb - v(1)) < 1e-6 && abs(vc - v(2)) < 1e-6, 'the simulator agrees')
disp('two equations, two voltages')
```

```text
two equations, two voltages
```

### Answer

$V_b = 5$ V and $V_c = 2.5$ V.

## Limits

Diodes and transistors are not linear: a simulator solves a linear system again and again. The electronics course, next to this one, goes into the circuits.
