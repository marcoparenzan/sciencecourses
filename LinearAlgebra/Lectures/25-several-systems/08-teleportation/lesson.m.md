# 25.8 Teleportation

**Question.** How can the state of a qubit be moved using a shared pair and two ordinary bits?

**You need:** 25.6, 25.7. **You get:** a protocol, line by line.

## The picture

Before the correction Bob's qubit is one of four; after it, always the original.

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
function v = corrected(bob, m)
  v = bob(:, m + 1);
  if mod(m, 2) == 1, v = [0 1; 1 0] * v; end
  if m >= 2, v = [1 0; 0 -1] * v; end
end

psi = [0.6; 0.8i];
one = eye(2);
H = sqrt(0.5) * [1 1; 1 -1];
CNOT = [1 0 0 0; 0 1 0 0; 0 0 0 1; 0 0 1 0];
s = sqrt(0.5);
bell = [s; 0; 0; s];
state = kron(kron(H, one), one) * (kron(CNOT, one) * kron(psi, bell));
bob = zeros(2, 4);
for m = 0:3
  v = state(2 * m + 1:2 * m + 2);
  bob(:, m + 1) = v / norm(v);
end
figure('Position', [100 100 700 600])
bloch_sphere()
for m = 1:4
  p = bloch(bob(:, m));
  plot3(p(1), p(2), p(3), 'o', 'Color', '#8c8c8c', 'MarkerSize', 8)
end
arrow3(bloch(psi), '#2a78d6', 'the state to move')
legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

Alice holds $\psi$ and half of a Bell pair. After CNOT and $H$ on her two qubits,

$$\tfrac12\sum_{m_1m_2}|m_1m_2\rangle\otimes X^{m_2}Z^{m_1}|\psi\rangle \tag{1}$$

She measures, sends $m_1m_2$, Bob applies $Z^{m_1}X^{m_2}$.

## Compute

```matlab
for m = 0:3
  fprintf('m = %d%d: Bob has %s\n', floor(m / 2), mod(m, 2), cx(corrected(bob, m), 3))
end
```

```text
m = 00: Bob has [0.6  0.8i]
m = 01: Bob has [0.6  0.8i]
m = 10: Bob has [0.6  0.8i]
m = 11: Bob has [0.6  0.8i]
```

## Check

```matlab
for m = 0:3
  check(abs(abs(psi' * corrected(bob, m)) - 1) < 1e-12, 'the original state')
end
disp('teleported in all four cases')
```

```text
teleported in all four cases
```

### Answer

Alice measures her two qubits jointly and sends the two bits; Bob applies the matching correction.

## Limits

Nothing travels faster than the two bits, and the original is destroyed: states cannot be copied.

## Exercises

1. What has Bob before receiving the bits?
2. Why can the state not be cloned?

### Solutions

1. The mixture $I/2$.
2. Cloning would not be linear.

## Summary

- Entanglement plus two bits carries one qubit.
