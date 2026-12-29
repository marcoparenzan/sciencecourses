# 4.9 Workshop: currents, mixtures and balances

**Question.** Three problems from three trades: two loops of a circuit, a mixture of acids, a weight on two ropes. What do they share?

**You need:** 4.6. **You get:** practice in writing $Ax = b$.

## The picture

A weight of 100 N hangs from two ropes, pulling at $150°$ and at $60°$. The three forces must add to zero:

```matlab
% Helpers of this lesson
function check(condition, what)
  if ~condition, error('check failed: %s', what); end
end

% A number with at most this many decimals.
function s = num(x, digits)
  if nargin < 2, digits = 4; end
  s = sprintf('%.*f', digits, x + 0);
  if any(s == '.'), s = regexprep(s, '\.?0+$', ''); end
  if strcmp(s, '-0'), s = '0'; end
end

function s = show(v, digits)
  s = '[';
  for k = 1:numel(v)
    if k > 1, s = [s ' ']; end
    if nargin < 2          % four decimals, or at most this many
      t = sprintf('%.4f', v(k) + 0);
      if strcmp(t, '-0.0000'), t = '0.0000'; end
    else
      t = num(v(k), digits);
    end
    s = [s t];
  end
  s = [s ']'];
end

% An arrow in the plane from start to start + v.
function arrow(v, color, label, start, width)
  if nargin < 3, label = ''; end
  if nargin < 4, start = [0 0]; end
  if nargin < 5, width = 2; end
  quiver(start(1), start(2), v(1), v(2), 0, 'Color', color, 'LineWidth', width, 'DisplayName', label);
  hold on
end
```

```matlab
u1 = [cosd(150); sind(150)];
u2 = [cosd(60); sind(60)];
up = [0; 100];
T = [u1 u2] \ up;

figure
arrow(T(1) * u1, '#2a78d6', 'rope 1')
arrow(T(2) * u2, '#eb6834', 'rope 2')
arrow([0 -100], '#000000', 'weight')
axis equal, grid on, xlim([-110 110]), ylim([-110 90]), legend('Location', 'southeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

**Ropes.** $T_1 u_1 + T_2 u_2 = (0, 100)$.

**Circuit.** Two loops share a resistor of $6\,\Omega$; the first also has $2\,\Omega$ and a 12 V source, the second $4\,\Omega$. Kirchhoff's voltage law around each loop:

$$\begin{bmatrix}8 & -6\\-6 & 10\end{bmatrix}\begin{bmatrix}i_1\\i_2\end{bmatrix} = \begin{bmatrix}12\\0\end{bmatrix} \tag{1}$$

**Mixture.** Make 6 litres at 20% from acids at 10% and 40%:

$$\begin{bmatrix}1&1\\0.1&0.4\end{bmatrix}\begin{bmatrix}x\\y\end{bmatrix} = \begin{bmatrix}6\\1.2\end{bmatrix} \tag{2}$$

## Compute

```matlab
current = [8 -6; -6 10] \ [12; 0];
litres = [1 1; 0.1 0.4] \ [6; 1.2];
fprintf('tensions (N):  %s\n', show(T, 2))
fprintf('currents (A):  %s\n', show(current, 4))
fprintf('litres:        %s\n', show(litres, 2))
```

```text
tensions (N):  [50 86.6]
currents (A):  [2.7273 1.6364]
litres:        [4 2]
```

## Check

Each answer against a physical balance:

```matlab
given = 12 * current(1);
heat = 2 * current(1)^2 + 4 * current(2)^2 + 6 * (current(1) - current(2))^2;
fprintf('power given %s W, turned into heat %s W\n', num(given), num(heat))
check(abs(given - heat) < 1e-9, 'energy')
check(abs(T(1) - 50) < 1e-9 && abs(T(2) - 50 * sqrt(3)) < 1e-9, 'tensions')
check(abs(0.1 * litres(1) + 0.4 * litres(2) - 0.2 * 6) < 1e-12, 'acid')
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
