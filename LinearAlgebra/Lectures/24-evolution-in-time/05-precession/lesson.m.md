# 24.5 Precession on the Bloch sphere

**Question.** A spin along $x$ sits in a magnetic field along $z$. What does it do?

**You need:** 24.3, 23.5. **You get:** Larmor precession.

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
Z = [1 0; 0 -1];
s = sqrt(0.5); omega = 1;
start = [s; s];                       % along x
times = linspace(0, 1.6 * pi, 100);
path = zeros(100, 3);
for k = 1:100, path(k, :) = bloch(expm(-1i * omega * times(k) / 2 * Z) * start); end
figure('Position', [100 100 700 600])
bloch_sphere()
plot3(path(:, 1), path(:, 2), path(:, 3), 'Color', '#2a78d6', 'LineWidth', 2)
arrow3(path(1, :), '#000000', 'start'), arrow3(path(end, :), '#eb6834', 'later')
legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

For $H = \tfrac12\hbar\omega Z$, $U(t) = \mathrm{diag}(e^{-i\omega t/2}, e^{i\omega t/2})$, so a state at polar angle $\theta$ has

$$\langle X\rangle = \sin\theta\cos\omega t, \quad \langle Y\rangle = \sin\theta\sin\omega t, \quad \langle Z\rangle = \cos\theta \tag{1}$$

The arrow turns about the field at frequency $\omega$.

## Compute

```matlab
plus_state = [s; s];
for t = [0 pi / 2 pi]
  fprintf('t = %s: %s\n', num(t, 3), show(bloch(expm(-1i * t / 2 * Z) * plus_state), 3))
end
```

```text
t = 0: [1 0 0]
t = 1.571: [0 1 0]
t = 3.142: [-1 0 0]
```

## Check

```matlab
q = bloch(expm(-1i * pi / 4 * Z) * plus_state);
check(abs(q(1)) < 1e-12 && abs(q(2) - 1) < 1e-12, 'a quarter turn takes x to y')
check(max(abs(path(:, 3))) < 1e-9, 'stays in the equatorial plane')
disp('precession about z')
```

```text
precession about z
```

### Answer

It turns in the equatorial plane about the field, keeping $\langle Z\rangle = 0$.

## Limits

The vector returns after $2\pi/\omega$ but the state vector returns only after $4\pi/\omega$.

## Exercises

1. A spin along $z$ in this field?
2. Frequency if the field doubles?

### Solutions

1. Nothing: it is an eigenstate.
2. Doubled.

## Summary

- A field rotates the Bloch arrow about itself.
