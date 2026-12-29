# 23.10 Density matrices: what we do not know

**Question.** Is a qubit that is $0$ or $1$ with equal chance the same as one in $|+\rangle$?

**You need:** 23.4, 18.6. **You get:** mixed states.

## The picture

Pure states are on the sphere, mixtures inside.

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
s = sqrt(0.5);
zero_state = [1; 0]; one_state = [0; 1]; plus_state = [s; s];
pure = plus_state * plus_state';
mixed = 0.5 * (zero_state * zero_state') + 0.5 * (one_state * one_state');
figure('Position', [100 100 700 600])
bloch_sphere()
arrow3(bloch(pure), '#2a78d6', '|+>')
m = bloch(mixed);
plot3(m(1), m(2), m(3), 'o', 'Color', '#eb6834', 'MarkerSize', 9)
legend('Location', 'northwest'), title('the mixture is the centre (orange)')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

With states $\psi_k$ with probabilities $p_k$:

$$\rho = \sum_k p_k |\psi_k\rangle\langle\psi_k|, \qquad \langle A\rangle = \operatorname{tr}(\rho A) \tag{1}$$

$\rho$ is Hermitian, positive, of trace 1. $\operatorname{tr}\rho^2 = 1$ exactly for pure states.

## Compute

```matlab
X = [0 1; 1 0];
fprintf('pure:\n%s\nmixed:\n%s\n', showmc(pure), showmc(mixed))
fprintf('<X>: pure %s, mixed %s\n', num(real(trace(pure * X)), 2), num(real(trace(mixed * X)), 2))
fprintf('purity: pure %s, mixed %s\n', num(real(trace(pure * pure)), 2), num(real(trace(mixed * mixed)), 2))
```

```text
pure:
[ 0.5  0.5 ]
[ 0.5  0.5 ]
mixed:
[ 0.5    0 ]
[   0  0.5 ]
<X>: pure 1, mixed 0
purity: pure 1, mixed 0.5
```

## Check

```matlab
check(abs(real(trace(pure * X)) - 1) < 1e-12 && abs(trace(mixed * X)) < 1e-12, 'X tells them apart')
check(abs(real(trace(mixed)) - 1) < 1e-12 && abs(real(trace(mixed * mixed)) - 0.5) < 1e-12, 'trace 1, purity 1/2')
disp('superposition is not ignorance')
```

```text
superposition is not ignorance
```

### Answer

No. Both give 0 and 1 equally, but measuring $X$ is certain for $|+\rangle$ and random for the mixture.

## Limits

Different mixtures can have the same $\rho$ and are then indistinguishable.

## Exercises

1. $\rho$ for equal mixture of $|+\rangle$ and $|-\rangle$?
2. Bloch point of $\mathrm{diag}(0.8, 0.2)$?

### Solutions

1. $I/2$, the same as above.
2. $(0, 0, 0.6)$.

## Summary

- $\rho$ holds everything measurements can tell.
