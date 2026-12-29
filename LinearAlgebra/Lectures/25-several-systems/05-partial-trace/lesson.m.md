# 25.5 Partial trace and reduced states

**Question.** What is the state of one qubit of a Bell pair?

**You need:** 25.4, 23.10. **You get:** how to forget a part.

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

% The density matrix of the first part (size a) of a pair, after tracing out the second (size b).
function r = partial_trace(rho, a, b)
  r = zeros(a, a);
  for i = 1:a
    for j = 1:a
      for k = 1:b
        r(i, j) = r(i, j) + rho((i - 1) * b + k, (j - 1) * b + k);
      end
    end
  end
end
```

```matlab
s = sqrt(0.5);
figure('Position', [100 100 700 600])
bloch_sphere()
degrees = [0 20 45];
colours = {'#2a78d6', '#eb6834', '#000000'};
for k = 1:3
  psi = [cosd(degrees(k)); 0; 0; sind(degrees(k))];
  p = bloch(partial_trace(psi * psi', 2, 2));
  plot3(p(1), p(2), p(3), 'o', 'Color', colours{k}, 'MarkerSize', 9)
end
title('one qubit of the pair, at θ = 0, 20, 45')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$\rho_A = \operatorname{tr}_B\rho, \qquad (\rho_A)_{ij} = \sum_k \rho_{ik,jk} \tag{1}$$

It gives all averages of operators on A alone: $\operatorname{tr}(\rho_A M) = \operatorname{tr}(\rho\, M\otimes I)$.

## Compute

```matlab
bell = [s; 0; 0; s];
rho_a = partial_trace(bell * bell', 2, 2);
fprintf('rho_A =\n%s\n', showmc(rho_a))
fprintf('purity %s\n', num(real(trace(rho_a * rho_a)), 2))
```

```text
rho_A =
[ 0.5    0 ]
[   0  0.5 ]
purity 0.5
```

## Check

```matlab
check(max(max(abs(rho_a - 0.5 * eye(2)))) < 1e-12, 'I/2')
Z = [1 0; 0 -1];
whole = bell' * kron(Z, eye(2)) * bell;
check(abs(whole - trace(rho_a * Z)) < 1e-12, 'same average')
disp('completely unknown alone')
```

```text
completely unknown alone
```

### Answer

$I/2$, the centre of the sphere: nothing is known about it alone, although the pair is known exactly.

## Limits

The reduced states do not fix the whole: many pairs share the same $\rho_A$ and $\rho_B$.

## Exercises

1. $\rho_A$ for a product state?
2. Can an operation on B change $\rho_A$?

### Solutions

1. $|a\rangle\langle a|$, pure.
2. No, not on average.

## Summary

- A part of an entangled whole is in a mixed state.
