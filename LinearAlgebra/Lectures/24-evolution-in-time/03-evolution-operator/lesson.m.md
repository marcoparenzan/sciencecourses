# 24.3 U(t) = e^(−iHt/ħ)

**Question.** What is $U(t)$ for $H = \tfrac12\omega Z + \tfrac12\Omega X$?

**You need:** 24.2, 15.5, 18.9. **You get:** the solution as one matrix.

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
X = [0 1; 1 0];
Z = [1 0; 0 -1];
H = 0.5 * Z + 0.5 * X;
times = linspace(0, 2 * pi / sqrt(2), 120);
path = zeros(120, 3);
for k = 1:120, path(k, :) = bloch(expm(-1i * times(k) * H) * [1; 0]); end
figure('Position', [100 100 700 600])
bloch_sphere(22, -40)
plot3(path(:, 1), path(:, 2), path(:, 3), 'Color', '#2a78d6', 'LineWidth', 2)
s = sqrt(0.5);
arrow3([s 0 s], '#eb6834', 'axis of H')
legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$U(t) = e^{-iHt/\hbar} \tag{1}$$

For $H = \tfrac12\,\Omega_R\,(n\cdot\sigma)$ with a unit vector $n$, since $(n\cdot\sigma)^2 = I$:

$$U(t) = \cos\tfrac{\Omega_Rt}{2}\,I - i\sin\tfrac{\Omega_Rt}{2}\,(n\cdot\sigma) \tag{2}$$

a rotation of the Bloch sphere about $n$ by the angle $\Omega_R t$.

## Compute

```matlab
time = 1.7; rabi = sqrt(2);
n = s * (X + Z);
formula = cos(rabi * time / 2) * eye(2) - 1i * sin(rabi * time / 2) * n;
U = expm(-1i * time * H);
fprintf('U =\n%s\n', showmc(U))
```

```text
U =
[ 0.3604-0.6596i        -0.6596i ]
[       -0.6596i  0.3604+0.6596i ]
```

## Check

```matlab
check(max(max(abs(U - formula))) < 1e-12, 'formula (2)')
check(max(max(abs(U' * U - eye(2)))) < 1e-12, 'unitary')
disp('a rotation about (1,0,1)')
```

```text
a rotation about (1,0,1)
```

### Answer

Formula (2) with $n = (1,0,1)/\sqrt2$ and $\Omega_R = \sqrt{\omega^2+\Omega^2}$.

## Limits

$e^{-i(H_1+H_2)t} \ne e^{-iH_1t}e^{-iH_2t}$ when they do not commute (15.11).

## Exercises

1. $U(2\pi/\Omega_R)$?
2. $U(s)U(t)$?

### Solutions

1. $-I$: a full turn of the sphere flips the sign of the vector.
2. $U(s+t)$.

## Summary

- The Hamiltonian is the generator; its exponential is the motion.
