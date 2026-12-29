# 17.1 A circle becomes an ellipse

**Question.** What are the longest and shortest radius of the image of the unit circle under $\begin{bmatrix}3&0\\4&5\end{bmatrix}$?

**You need:** 2.1, 16.4. **You get:** singular values, seen.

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

% An arrow in the plane from start to start + v.
function arrow(v, color, label, start, width)
  if nargin < 3, label = ''; end
  if nargin < 4, start = [0 0]; end
  if nargin < 5, width = 2; end
  quiver(start(1), start(2), v(1), v(2), 0, 'Color', color, 'LineWidth', width, 'DisplayName', label);
  hold on
end

function circle(radius, centre, color, width)
  if nargin < 1, radius = 1; end
  if nargin < 2, centre = [0 0]; end
  if nargin < 3, color = '#8c8c8c'; end
  if nargin < 4, width = 1; end
  t = linspace(0, 2 * pi, 241);
  plot(centre(1) + radius * cos(t), centre(2) + radius * sin(t), 'Color', color, 'LineWidth', width); hold on
end

% Thin SVD with a fixed choice of signs: the largest component of each left singular vector is positive.
function [U, s, V] = svd_signed(A)
  [U, D, V] = svd(A, 'econ');
  s = diag(D)';
  for j = 1:numel(s)
    sizes = abs(U(:, j));
    lead = find(sizes >= max(sizes) - 1e-9, 1);
    if U(lead, j) < 0
      U(:, j) = -U(:, j);
      V(:, j) = -V(:, j);
    end
  end
end
```

```matlab
A = [3 0; 4 5];
t = linspace(0, 2 * pi, 721);
image_of = A * [cos(t); sin(t)];
[U, S, V] = svd_signed(A);
figure('Position', [100 100 600 600])
circle()
plot(image_of(1, :), image_of(2, :), 'Color', '#000000', 'LineWidth', 2)
arrow(S(1) * U(:, 1), '#2a78d6', 'longest'), arrow(S(2) * U(:, 2), '#eb6834', 'shortest')
axis equal, grid on, legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

The image of the unit circle under any matrix is an ellipse (possibly flat). Its half-axes are the **singular values** $\sigma_1 \ge \sigma_2 \ge 0$:

$$\sigma_1 = \max_{|x|=1} |Ax|, \qquad \sigma_2 = \min_{|x|=1}|Ax| \quad (2\times2) \tag{1}$$

Since $|Ax|^2 = x^\mathsf{T}(A^\mathsf{T}A)x$, the $\sigma_k^2$ are the eigenvalues of $A^\mathsf{T}A$.

## Compute

```matlab
lengths = sqrt(sum(image_of .^ 2, 1));
fprintf('longest %s, shortest %s\n', num(max(lengths)), num(min(lengths)))
fprintf('singular values %s\n', show(S))
```

```text
longest 6.7082, shortest 2.2361
singular values [6.7082 2.2361]
```

## Check

```matlab
check(abs(S(1) - 3 * sqrt(5)) < 1e-9 && abs(S(2) - sqrt(5)) < 1e-9, '3 sqrt5 and sqrt5')
check(abs(max(lengths) - S(1)) < 1e-3 && abs(min(lengths) - S(2)) < 1e-3, 'the circle agrees')
check(abs(S(1) * S(2) - abs(det(A))) < 1e-9, 'area factor')
disp('half-axes of the ellipse')
```

```text
half-axes of the ellipse
```

### Answer

$3\sqrt5 \approx 6.708$ and $\sqrt5 \approx 2.236$.

## Limits

These are not the eigenvalues, which here are 3 and 5.

## Exercises

1. Singular values of a rotation?
2. Of a projection onto a line?

### Solutions

1. $1, 1$.
2. $1, 0$.

## Summary

- Every matrix turns circles into ellipses; the half-axes are its singular values.
