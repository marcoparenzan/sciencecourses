# 13.9 Gershgorin's discs

**Question.** Without computing eigenvalues, can $\begin{bmatrix}5&1&0\\1&-4&1\\0&1&8\end{bmatrix}$ be singular?

**You need:** 13.2, 12.2. **You get:** bounds on eigenvalues at a glance.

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
```

```matlab
A = [5 1 0; 1 -4 1; 0 1 8];
radius = sum(abs(A), 2) - abs(diag(A));
w = eig_sorted(A);
figure('Position', [100 100 900 400])
for i = 1:3, circle(radius(i), [A(i, i) 0], '#2a78d6'), end
plot(real(w), imag(w), 'o', 'Color', '#000000', 'DisplayName', 'eigenvalues')
plot(0, 0, 'x', 'Color', '#eb6834', 'MarkerSize', 10, 'DisplayName', 'zero')
axis equal, xlim([-5 11]), ylim([-3 3]), grid on, legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

Every eigenvalue lies in some disc

$$|\lambda - a_{ii}| \le r_i = \sum_{j \ne i} |a_{ij}| \tag{1}$$

(take the largest component of the eigenvector in row $i$ of $Ax = \lambda x$). If no disc reaches 0, the matrix is invertible: this is **diagonal dominance**.

## Compute

```matlab
fprintf('centres 5, -4, 8; radii %s\n', show(radius, 2))
fprintf('eigenvalues %s\n', cx(w, 3))
```

```text
centres 5, -4, 8; radii [1 2 1]
eigenvalues [8.085  5.106  -4.191]
```

## Check

```matlab
for k = 1:3, check(any(abs(w(k) - diag(A)) <= radius + 1e-9), 'in a disc'), end
check(all(abs(diag(A)) > radius) && abs(det(A)) > 1, 'invertible')
disp('0 is outside every disc')
```

```text
0 is outside every disc
```

### Answer

No: zero lies outside all three discs.

## Limits

A disc reaching 0 decides nothing: the matrix may still be invertible.

## Exercises

1. Discs of a diagonal matrix?
2. The same bound with columns?

### Solutions

1. Points: the eigenvalues themselves.
2. Also true, since $A^\mathsf{T}$ has the same eigenvalues.

## Summary

- Eigenvalues stay near the diagonal when the rest is small.
