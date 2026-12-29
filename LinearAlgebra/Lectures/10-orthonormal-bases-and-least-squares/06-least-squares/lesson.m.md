# 10.6 When there is no solution: least squares

**Question.** Which line $y = c + dx$ best fits the points $(0,1)$, $(1,3)$, $(2,4)$, $(3,4)$?

**You need:** 9.4. **You get:** the best answer to an impossible system.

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
```

```matlab
x = [0; 1; 2; 3]; y = [1; 3; 4; 4];
A = [ones(4, 1) x];
c = (A' * A) \ (A' * y);
figure
t = linspace(-0.5, 3.5);
plot(t, c(1) + c(2) * t, 'Color', '#2a78d6', 'LineWidth', 2, 'DisplayName', 'best line'), hold on
for i = 1:4
  plot([x(i) x(i)], [y(i) c(1) + c(2) * x(i)], 'Color', '#eb6834', 'LineWidth', 2)
end
plot(x, y, 'o', 'Color', '#000000', 'MarkerSize', 8, 'DisplayName', 'data')
grid on, legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

Four equations $c + d x_i = y_i$ in two unknowns: no solution. Minimise the sum of squares of the **residuals**:

$$\lVert A\hat x - y\rVert^2 = \sum_i (c + d x_i - y_i)^2 \tag{1}$$

The minimum solves $A^\mathsf{T}A\hat x = A^\mathsf{T}y$.

## Compute

```matlab
fprintf('A^T A =\n%s\n', showm(A' * A))
fprintf('c = %s, d = %s\n', num(c(1)), num(c(2)))
residual = y - A * c;
fprintf('residuals %s, sum of squares %s\n', show(residual, 2), num(dot(residual, residual)))
```

```text
A^T A =
[ 4   6 ]
[ 6  14 ]
c = 1.5, d = 1
residuals [-0.5 0.5 0.5 -0.5], sum of squares 1
```

## Check

Any nearby line does worse:

```matlab
loss = @(a, b) sum((a + b * x - y).^2);
for step = [0.1 -0.1 0 0; 0 0 0.1 -0.1]
  check(loss(c(1) + step(1), c(2) + step(2)) > loss(c(1), c(2)), 'worse')
end
check(abs(c(1) - 1.5) < 1e-12 && abs(c(2) - 1) < 1e-12 && abs(loss(1.5, 1) - 1) < 1e-12, 'y = 1.5 + x')
disp('minimum')
```

```text
minimum
```

### Answer

$y = 1.5 + x$, with a sum of squared residuals of 1.

## Limits

Squares give much weight to outliers, and only vertical errors are counted here.

## Exercises

1. What best constant fits the same data?
2. What do the residuals of a line with intercept sum to?

### Solutions

1. The mean, 3.
2. Zero: they are orthogonal to the column of ones.

## Summary

- No solution: project $b$ onto the column space.
