# 13.5 Rotations have no real eigenvectors

**Question.** Can a turn by $90^\circ$ keep any direction?

**You need:** 13.2, 12.1. **You get:** complex eigenvalues.

## The picture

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

% An arrow in the plane from start to start + v.
function arrow(v, color, label, start, width)
  if nargin < 3, label = ''; end
  if nargin < 4, start = [0 0]; end
  if nargin < 5, width = 2; end
  quiver(start(1), start(2), v(1), v(2), 0, 'Color', color, 'LineWidth', width, 'DisplayName', label);
  hold on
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

function circle(radius, centre, color, width)
  if nargin < 1, radius = 1; end
  if nargin < 2, centre = [0 0]; end
  if nargin < 3, color = '#8c8c8c'; end
  if nargin < 4, width = 1; end
  t = linspace(0, 2 * pi, 241);
  plot(centre(1) + radius * cos(t), centre(2) + radius * sin(t), 'Color', color, 'LineWidth', width); hold on
end

% Eigenvalues (largest real part first) and unit eigenvectors, the largest component of each real and positive.
function [w, v] = eig_sorted(A)
  [V, D] = eig(A);
  w = diag(D);
  [~, order] = sortrows([-round(real(w) * 1e9) / 1e9, -imag(w)]);
  w = w(order); v = V(:, order);
  for j = 1:size(v, 2)
    magnitude = abs(v(:, j));
    k = find(magnitude >= max(magnitude) - 1e-9, 1);
    v(:, j) = v(:, j) * (conj(v(k, j)) / abs(v(k, j)));
  end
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
```

```matlab
J = [0 -1; 1 0];
figure('Position', [100 100 600 600])
circle()
angles = linspace(0.2, 2 * pi + 0.2, 7);
for t = angles(1:6)
  v = [cos(t); sin(t)];
  arrow(v, '#2a78d6'), arrow(J * v, '#eb6834')
end
axis equal, xlim([-1.4 1.4]), ylim([-1.4 1.4]), title('every arrow turns')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

For the turn by $\theta$, $\det(R - \lambda I) = \lambda^2 - 2\lambda\cos\theta + 1$, with roots

$$\lambda = \cos\theta \pm i\sin\theta \tag{1}$$

The eigenvectors are complex: for $J$, $(1, -i)$ with $i$ and $(1, i)$ with $-i$. In three dimensions a rotation has one real eigenvector: its **axis**, with $\lambda = 1$.

## Compute

```matlab
[w, v] = eig_sorted(J);
fprintf('eigenvalues %s\n', cx(w))
fprintf('%s\n', showmc(v))
turn3 = [0 0 1; 1 0 0; 0 1 0];
fprintf('a turn of space: %s\n', cx(eig_sorted(turn3), 3))
```

```text
eigenvalues [i  -i]
[   0.7071   0.7071 ]
[ -0.7071i  0.7071i ]
a turn of space: [1  -0.5+0.866i  -0.5-0.866i]
```

## Check

```matlab
x = [1; -1i];
check(max(abs(J * x - 1i * x)) < 1e-12, 'J x = i x')
check(isequal(turn3 * [1; 1; 1], [1; 1; 1]), 'axis (1,1,1)')
disp('no real direction in the plane; an axis in space')
```

```text
no real direction in the plane; an axis in space
```

### Answer

No real one, unless the turn is by $0^\circ$ or $180^\circ$. The eigenvalues are $\pm i$.

## Limits

A complex eigenvector is not an arrow of the plane; 13.6 says what it describes.

## Exercises

1. Eigenvalues of a turn by $180^\circ$?
2. $|\lambda|$ for any rotation?

### Solutions

1. $-1$ twice.
2. 1: lengths are kept.

## Summary

- Rotation eigenvalues are $e^{\pm i\theta}$.
- A rotation of space keeps its axis.
