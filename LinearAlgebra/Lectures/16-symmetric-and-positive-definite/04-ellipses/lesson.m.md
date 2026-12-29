# 16.4 Ellipses and principal axes

**Question.** What are the axes of the ellipse $5x^2 + 6xy + 5y^2 = 8$?

**You need:** 16.3. **You get:** eigenvalues as sizes of an ellipse.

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
A = [5 3; 3 5];
[w, Q] = eig_sorted(A);
w = real(w); Q = real(Q);
half_axis = sqrt(8 ./ w);
t = linspace(0, 2 * pi, 200);
points = Q * [half_axis(1) * cos(t); half_axis(2) * sin(t)];
figure('Position', [100 100 600 600])
plot(points(1, :), points(2, :), 'Color', '#000000', 'LineWidth', 2), hold on
arrow(half_axis(1) * Q(:, 1), '#2a78d6', 'short axis'), arrow(half_axis(2) * Q(:, 2), '#eb6834', 'long axis')
axis equal, xlim([-2 2]), ylim([-2 2]), grid on, legend('Location', 'southwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

With $A$ positive definite, $x^\mathsf{T}Ax = c$ reads $\lambda_1y_1^2 + \lambda_2y_2^2 = c$: an ellipse with half-axes

$$a_k = \sqrt{c/\lambda_k} \quad\text{along } q_k \tag{1}$$

Large eigenvalue, short axis.

## Compute

```matlab
fprintf('eigenvalues %s, half-axes %s\n', show(w, 2), show(half_axis, 2))
```

```text
eigenvalues [8 2], half-axes [1 2]
```

## Check

```matlab
for p = points, check(abs(p' * A * p - 8) < 1e-9, 'on the ellipse'), end
check(abs(half_axis(1) - 1) < 1e-9 && abs(half_axis(2) - 2) < 1e-9, '1 and 2')
disp('half-axes 1 and 2')
```

```text
half-axes 1 and 2
```

### Answer

Half-length 1 along $(1,1)$ and 2 along $(1,-1)$.

## Limits

With eigenvalues of mixed sign the curve is a hyperbola.

## Exercises

1. Half-axes of $x^2/9 + y^2 = 1$?
2. Area of an ellipse from $\det A$?

### Solutions

1. 3 and 1.
2. $\pi c/\sqrt{\det A}$.

## Summary

- Eigenvectors are the axes; eigenvalues fix their lengths.
