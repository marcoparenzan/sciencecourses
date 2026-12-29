# 23.5 The qubit and the Bloch sphere

**Question.** Where on a sphere is $\cos\frac\theta2|0\rangle + e^{i\varphi}\sin\frac\theta2|1\rangle$?

**You need:** 23.2, 18.9. **You get:** every qubit state as a direction in space.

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
s = sqrt(0.5);
figure('Position', [100 100 700 600])
bloch_sphere(22, -20)
states = {[1; 0], [s; s], [s; 1i * s], [cos(pi / 6); sin(pi / 6)]};
colours = {'#000000', '#2a78d6', '#eb6834', '#1b9e5a'};
names = {'|0>', '|+>', '|i>', 'θ = 60°'};
for k = 1:4, arrow3(bloch(states{k}), colours{k}, names{k}), end
legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

Up to a phase every qubit is

$$|\psi\rangle = \cos\tfrac\theta2|0\rangle + e^{i\varphi}\sin\tfrac\theta2|1\rangle \tag{1}$$

and its point is $(\sin\theta\cos\varphi, \sin\theta\sin\varphi, \cos\theta) = (\langle X\rangle, \langle Y\rangle, \langle Z\rangle)$. **Orthogonal states are opposite points**: angles on the sphere are twice those of the vectors.

## Compute

```matlab
th = pi / 3; ph = pi / 4;
psi = [cos(th / 2); exp(1i * ph) * sin(th / 2)];
fprintf('point %s\n', show(bloch(psi), 4))
```

```text
point [0.6124 0.6124 0.5]
```

## Check

```matlab
r = bloch(psi);
check(abs(r(1) - sin(th) * cos(ph)) < 1e-12 && abs(r(2) - sin(th) * sin(ph)) < 1e-12 && abs(r(3) - cos(th)) < 1e-12, 'spherical coordinates')
check(abs(norm(r) - 1) < 1e-12, 'on the sphere')
disp('direction (theta, phi)')
```

```text
direction (theta, phi)
```

### Answer

At polar angle $\theta$ from $|0\rangle$ and azimuth $\varphi$.

## Limits

The picture exists for one qubit only; two need more than two spheres (25.3).

## Exercises

1. Points of $|1\rangle$ and $|-\rangle$?
2. Which states are on the equator?

### Solutions

1. South pole; $-x$.
2. Those with equal probabilities for 0 and 1.

## Summary

- A qubit is a direction in space.
