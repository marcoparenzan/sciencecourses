# 13.8 The power method

**Question.** How can we find the largest eigenvalue using only multiplications?

**You need:** 13.1. **You get:** the simplest eigenvalue algorithm.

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
```

```matlab
A = [2 1; 1 2];
x = [1; 0];
figure('Position', [100 100 600 600])
circle()
estimates = [];
for k = 1:8
  arrow(x, '#2a78d6')
  y = A * x;
  estimates = [estimates dot(x, y)];
  x = y / norm(y);
end
arrow(x, '#000000', 'after 8 steps')
axis equal, xlim([-0.2 1.4]), ylim([-0.2 1.4]), legend('Location', 'southeast'), title('the arrow leans to (1,1)')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

Write $x = \sum c_k v_k$ in eigenvectors. Then

$$A^m x = \sum_k c_k \lambda_k^m v_k = \lambda_1^m\Big(c_1 v_1 + \sum_{k>1} c_k (\lambda_k/\lambda_1)^m v_k\Big) \tag{1}$$

If $|\lambda_1| > |\lambda_k|$ and $c_1 \ne 0$, the direction tends to $v_1$. The error shrinks by $|\lambda_2/\lambda_1|$ per step.

## Compute

```matlab
fprintf('estimates %s\n', show(estimates, 6))
```

```text
estimates [2 2.8 2.97561 2.99726 2.999695 2.999966 2.999996 3]
```

## Check

```matlab
check(abs(estimates(end) - 3) < 1e-6, 'tends to 3')
check(abs(x(1) - x(2)) < 1e-3, 'tends to (1,1)')
disp('largest eigenvalue 3')
```

```text
largest eigenvalue 3
```

### Answer

Apply the matrix again and again, rescaling each time: the arrow turns towards the dominant eigenvector, and $x^\mathsf{T}Ax$ tends to $\lambda_1$.

## Limits

It fails when two eigenvalues share the largest modulus, for instance a complex pair.

## Exercises

1. How to get the smallest eigenvalue?
2. Starting exactly at $(1,-1)$, what happens?

### Solutions

1. Iterate with $A^{-1}$, solving a system each step.
2. It stays there: $c_1 = 0$.

## Summary

- Repeated application picks out the dominant direction.
