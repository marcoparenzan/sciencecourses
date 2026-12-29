# 13.6 Complex pairs: a rotation in disguise

**Question.** What does $\begin{bmatrix}1&-2\\1&-1\end{bmatrix}$ do when repeated?

**You need:** 13.5, 8.6. **You get:** the turn hidden in a real matrix.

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

% A matrix, one row per line, with the columns aligned.
function s = showm(A, digits)
  if nargin < 2, digits = 4; end
  if size(A, 2) == 0, s = '[no columns]'; return, end
  width = zeros(1, size(A, 2));
  for i = 1:size(A, 1)
    for j = 1:size(A, 2), width(j) = max(width(j), length(num(A(i, j), digits))); end
  end
  s = '';
  for i = 1:size(A, 1)
    if i > 1, s = [s sprintf('\n')]; end
    s = [s '['];
    for j = 1:size(A, 2)
      t = num(A(i, j), digits);
      s = [s ' ' repmat(' ', 1, width(j) - length(t) + (j > 1)) t];
    end
    s = [s ' ]'];
  end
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
```

```matlab
A = [1 -2; 1 -1];
x = [2; 1];
orbit = x;
for k = 1:4, orbit = [orbit A * orbit(:, end)]; end
figure('Position', [100 100 600 600])
plot(orbit(1, :), orbit(2, :), '--', 'Color', '#8c8c8c'), hold on
for k = 1:4, arrow(orbit(:, k), '#2a78d6'), end
axis equal, xlim([-3 3]), ylim([-3 3]), grid on, title('four steps and back')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

Let $\lambda = a - bi$ ($b \ne 0$) with eigenvector $u + iv$. With $P = [u\ v]$:

$$A = P\begin{bmatrix}a&-b\\b&a\end{bmatrix}P^{-1} \tag{1}$$

In the basis $u, v$ the movement is the complex number $a + bi$: a turn by its angle and a stretch by $|\lambda|$. Here $\lambda = \pm i$, so it is a quarter turn on an ellipse.

## Compute

```matlab
[w, V] = eig_sorted(A);
pair = V(:, 2);                      % the eigenvalue with negative imaginary part
a = real(w(2)); b = -imag(w(2));
P = [real(pair) imag(pair)];
C = [a -b; b a];
fprintf('eigenvalues %s\n', cx(w))
fprintf('P C P^-1 =\n%s\n', showm(P * C * inv(P)))
```

```text
eigenvalues [i  -i]
P C P^-1 =
[ 1  -2 ]
[ 1  -1 ]
```

## Check

```matlab
D = P * C * inv(P) - A;
check(max(abs(D(:))) < 1e-9, 'A = P C P^-1')
check(norm(orbit(:, 5) - x) == 0, 'period 4')
disp('a quarter turn in a skew basis')
```

```text
a quarter turn in a skew basis
```

### Answer

It moves points around an ellipse, returning after four steps: $A^4 = I$.

## Limits

If $|\lambda| \ne 1$ the orbit is a spiral, inward or outward.

## Exercises

1. $A^2$ for this matrix?
2. What orbit has $|\lambda| < 1$?

### Solutions

1. $-I$.
2. A spiral towards the origin.

## Summary

- A complex pair is a turn and a stretch, seen in a skew basis.
