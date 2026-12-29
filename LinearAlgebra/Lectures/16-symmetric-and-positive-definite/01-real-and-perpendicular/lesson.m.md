# 16.1 Real eigenvalues, perpendicular eigenvectors

**Question.** Why can a symmetric matrix not rotate?

**You need:** 13.1, 9.1. **You get:** the two properties of $A^\mathsf{T} = A$.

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
A = [3 1; 1 2];
[w, Q] = eig_sorted(A);
w = real(w); Q = real(Q);
t = linspace(0, 2 * pi, 200);
image_of = A * [cos(t); sin(t)];
figure('Position', [100 100 600 600])
circle()
plot(image_of(1, :), image_of(2, :), 'Color', '#8c8c8c', 'LineWidth', 2)
arrow(w(1) * Q(:, 1), '#2a78d6', 'first'), arrow(w(2) * Q(:, 2), '#eb6834', 'second')
axis equal, grid on, legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

For real symmetric $A$: with $Av = \lambda v$, the number $\bar v^\mathsf{T}Av$ equals its own conjugate, so $\lambda$ is **real**. And if $\lambda_1 \ne \lambda_2$,

$$\lambda_1 v_1^\mathsf{T}v_2 = (Av_1)^\mathsf{T}v_2 = v_1^\mathsf{T}Av_2 = \lambda_2 v_1^\mathsf{T}v_2 \tag{1}$$

so $v_1^\mathsf{T}v_2 = 0$: **perpendicular**.

## Compute

```matlab
fprintf('eigenvalues %s\n', show(w))
fprintf('dot of the eigenvectors: %s\n', num(dot(Q(:, 1), Q(:, 2)), 10))
```

```text
eigenvalues [3.6180 1.3820]
dot of the eigenvectors: 0
```

## Check

```matlab
check(abs(dot(Q(:, 1), Q(:, 2))) < 1e-9, 'perpendicular')
check(abs(w(1) - (5 + sqrt(5)) / 2) < 1e-9, 'real root')
disp('a stretch along perpendicular axes')
```

```text
a stretch along perpendicular axes
```

### Answer

A rotation has complex eigenvalues; a symmetric matrix has only real ones, with perpendicular directions.

## Limits

A non-symmetric matrix may have real eigenvalues too, but then the directions are generally skew.

## Exercises

1. Is $A^\mathsf{T}A$ symmetric?
2. Sum of symmetric matrices?

### Solutions

1. Yes, always.
2. Symmetric.

## Summary

- Symmetric: real stretches along perpendicular axes.
