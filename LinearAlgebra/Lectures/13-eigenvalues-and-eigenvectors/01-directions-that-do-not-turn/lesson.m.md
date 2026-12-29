# 13.1 Directions that do not turn

**Question.** Which arrows does $\begin{bmatrix}2&1\\1&2\end{bmatrix}$ only stretch?

**You need:** 2.1, 7.2. **You get:** eigenvectors and eigenvalues.

## The picture

Send arrows of the unit circle through the matrix: most of them turn.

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
A = [2 1; 1 2];
figure('Position', [100 100 600 600])
circle()
for t = linspace(0, 2 * pi, 17)
  v = [cos(t); sin(t)];
  w = A * v;
  plot([v(1) w(1)], [v(2) w(2)], 'Color', '#8c8c8c', 'LineWidth', 0.8)
end
s = sqrt(0.5);
arrow([3*s 3*s], '#2a78d6', 'stretched 3 times'), arrow([s -s], '#eb6834', 'unchanged')
axis equal, xlim([-3.5 3.5]), ylim([-3.5 3.5]), legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

A non-zero $x$ is an **eigenvector** with **eigenvalue** $\lambda$ when

$$Ax = \lambda x \tag{1}$$

that is $(A - \lambda I)x = 0$: $x$ is in the null space of $A - \lambda I$. So (1) has a solution exactly when

$$\det(A - \lambda I) = 0 \tag{2}$$

## Compute

```matlab
[values, vectors] = eig_sorted(A);
fprintf('eigenvalues %s\n', cx(values))
fprintf('eigenvectors in the columns:\n%s\n', showmc(vectors))
```

```text
eigenvalues [3  1]
eigenvectors in the columns:
[ 0.7071   0.7071 ]
[ 0.7071  -0.7071 ]
```

## Check

```matlab
check(abs(values(1) - 3) < 1e-9 && abs(values(2) - 1) < 1e-9, '3 and 1')
check(norm(A * [1; 1] - [3; 3]) == 0, '(1,1) is stretched by 3')
check(norm(A * [1; -1] - [1; -1]) == 0, '(1,-1) is unchanged')
disp('two directions that do not turn')
```

```text
two directions that do not turn
```

### Answer

The arrows along $(1,1)$, stretched 3 times, and along $(1,-1)$, left as they are.

## Limits

Eigenvectors are directions: any non-zero multiple serves. The zero vector is excluded.

## Exercises

1. Eigenvalues of $2I$?
2. If $Ax = \lambda x$, what is $A^2x$?

### Solutions

1. 2, twice; every direction.
2. $\lambda^2 x$.

## Summary

- Eigenvector: a direction the movement keeps.
- Eigenvalue: the stretch along it.
