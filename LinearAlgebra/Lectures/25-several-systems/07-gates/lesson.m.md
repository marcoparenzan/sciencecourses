# 25.7 Quantum gates as matrices

**Question.** Is there a gate which, applied twice, is NOT?

**You need:** 25.2, 24.7. **You get:** circuits as matrix products.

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

function arrow3(v, color, label)
  if nargin < 3, label = ''; end
  quiver3(0, 0, 0, v(1), v(2), v(3), 0, 'Color', color, 'LineWidth', 2, 'DisplayName', label);
  hold on
end

% 3-D axes: a box of half side radius, seen from this direction.
function space(radius, elevation, azimuth)
  hold on
  view(azimuth + 90, elevation);
  xlim(radius * 4 / 3 * [-1 1]); ylim(radius * 4 / 3 * [-1 1]); zlim(radius * [-1 1]);
  grid on
end

% A complex number as a+bi, or a list of them, with at most this many decimals.
function s = cx(z, digits)
  if nargin < 2, digits = 4; end
  if numel(z) > 1
    s = '[';
    for k = 1:numel(z)
      if k > 1, s = [s '  ']; end
      s = [s cx(z(k), digits)];
    end
    s = [s ']'];
    return
  end
  re = num(real(z), digits); im = num(imag(z), digits);
  if strcmp(im, '0'), s = re; return, end
  if strcmp(im, '1'), unit = 'i'; elseif strcmp(im, '-1'), unit = '-i'; else, unit = [im 'i']; end
  if strcmp(re, '0'), s = unit; elseif unit(1) == '-', s = [re unit]; else, s = [re '+' unit]; end
end

% A complex matrix, one row per line, with the columns aligned.
function s = showmc(A, digits)
  if nargin < 2, digits = 4; end
  width = zeros(1, size(A, 2));
  for i = 1:size(A, 1)
    for j = 1:size(A, 2), width(j) = max(width(j), length(cx(A(i, j), digits))); end
  end
  s = '';
  for i = 1:size(A, 1)
    if i > 1, s = [s sprintf('\n')]; end
    s = [s '['];
    for j = 1:size(A, 2)
      t = cx(A(i, j), digits);
      s = [s ' ' repmat(' ', 1, width(j) - length(t) + (j > 1)) t];
    end
    s = [s ' ]'];
  end
end

% The point of the Bloch sphere of a qubit state (a vector) or of a density matrix.
function r = bloch(state)
  if isvector(state)
    state = state(:);
    rho = state * state' / real(state' * state);
  else
    rho = state;
  end
  r = [2 * real(rho(2, 1)), 2 * imag(rho(2, 1)), real(rho(1, 1) - rho(2, 2))];
end

% The unit sphere: equator, two meridians, the three axes, |0> up and |1> down.
function bloch_sphere(elevation, azimuth)
  if nargin < 1, elevation = 20; azimuth = -55; end
  space(1.1, elevation, azimuth)
  t = linspace(0, 2 * pi, 121);
  zero = 0 * t; c = cos(t); s = sin(t);
  plot3(c, s, zero, 'Color', '#8c8c8c', 'LineWidth', 1), hold on
  plot3(c, zero, s, 'Color', '#8c8c8c', 'LineWidth', 0.6)
  plot3(zero, c, s, 'Color', '#8c8c8c', 'LineWidth', 0.6)
  plot3([-1 1], [0 0], [0 0], 'Color', '#8c8c8c', 'LineWidth', 0.6)
  plot3([0 0], [-1 1], [0 0], 'Color', '#8c8c8c', 'LineWidth', 0.6)
  plot3([0 0], [0 0], [-1 1], 'Color', '#8c8c8c', 'LineWidth', 0.6)
  text(0, 0, 1.15, '|0⟩'), text(0, 0, -1.25, '|1⟩'), text(1.25, 0, 0, 'x'), text(0, 1.25, 0, 'y')
end
```

```matlab
root = [0.5+0.5i, 0.5-0.5i; 0.5-0.5i, 0.5+0.5i];
X = [0 1; 1 0];
start = [1; 0];
times = linspace(0, pi, 60);
path = zeros(60, 3);
for k = 1:60, path(k, :) = bloch(expm(-1i * times(k) / 2 * X) * start); end
figure('Position', [100 100 700 600])
bloch_sphere()
plot3(path(:, 1), path(:, 2), path(:, 3), 'Color', '#2a78d6', 'LineWidth', 2)
arrow3([0 0 1], '#000000', 'start'), arrow3(bloch(root * start), '#eb6834', 'after one √X')
legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

| Gate | Matrix | On the sphere |
|---|---|---|
| $X$ | $\begin{bmatrix}0&1\\1&0\end{bmatrix}$ | half turn about $x$ |
| $H$ | $\tfrac1{\sqrt2}\begin{bmatrix}1&1\\1&-1\end{bmatrix}$ | swaps $x$ and $z$ |
| $T$ | $\mathrm{diag}(1, e^{i\pi/4})$ | $45^\circ$ about $z$ |
| CNOT | flips the target if the control is 1 | (two qubits) |

$H$, $T$ and CNOT approximate every unitary.

## Compute

```matlab
fprintf('√X =\n%s\n', showmc(root))
fprintf('√X √X =\n%s\n', showmc(root * root))
```

```text
√X =
[ 0.5+0.5i  0.5-0.5i ]
[ 0.5-0.5i  0.5+0.5i ]
√X √X =
[ 0  1 ]
[ 1  0 ]
```

## Check

```matlab
check(max(max(abs(root * root - X))) < 1e-12, 'X')
check(max(max(abs(root' * root - eye(2)))) < 1e-12, 'unitary')
disp('square root of NOT')
```

```text
square root of NOT
```

### Answer

Yes, $\sqrt X$: a quarter turn of the sphere. No classical gate does that.

## Limits

Real gates are noisy; long circuits need error correction.

## Exercises

1. $HZH$?
2. $T^2$?

### Solutions

1. $X$.
2. $\mathrm{diag}(1, i)$, the phase gate $S$.

## Summary

- A circuit is a product of unitaries.
