# 22.7 Gradient descent on a quadratic

**Question.** Why does downhill walking crawl along a narrow valley?

**You need:** 16.4, 14.4. **You get:** the role of the condition number in training.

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
```

```matlab
function path = walk(A, step, count)
  path = [4; 1];
  for k = 1:count
    path(:, end + 1) = path(:, end) - step * (A * path(:, end));
  end
end

A = [1 0; 0 25];
g = linspace(-4.5, 4.5, 60);
h = linspace(-1.5, 1.5, 60);
[u, v] = meshgrid(g, h);
figure('Position', [100 100 900 450])
contour(g, h, 0.5 * (u .* u + 25 * v .* v), [0.5 2 4.5 8 12.5], 'LineColor', '#8c8c8c'), hold on
zig = walk(A, 0.075, 30);
plot(zig(1, :), zig(2, :), 'o-', 'Color', '#eb6834', 'DisplayName', 'step 0.075')
slow = walk(A, 0.02, 30);
plot(slow(1, :), slow(2, :), 'o-', 'Color', '#2a78d6', 'DisplayName', 'step 0.02')
legend('Location', 'northeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

For $f = \tfrac12x^\mathsf{T}Ax$: $x_{k+1} = (I - \eta A)x_k$. It converges when $\eta < 2/\lambda_{\max}$; the best step is $2/(\lambda_{\max} + \lambda_{\min})$, with rate

$$\frac{\kappa - 1}{\kappa + 1} \tag{1}$$

## Compute

```matlab
rate = @(step) max(abs(1 - step * 1), abs(1 - step * 25));
for step = [0.02 2 / 26 0.079 0.081]
  fprintf('step %s: factor %s\n', num(step), num(rate(step), 3))
end
```

```text
step 0.02: factor 0.98
step 0.0769: factor 0.923
step 0.079: factor 0.975
step 0.081: factor 1.025
```

## Check

```matlab
check(abs(rate(2 / 26) - 24 / 26) < 1e-12, '(k-1)/(k+1)')
far = walk(A, 0.081, 50);
check(rate(0.081) > 1 && norm(far(:, end)) > 1, 'diverges just above 2/25')
disp('steep directions limit the step, flat ones set the time')
```

```text
steep directions limit the step, flat ones set the time
```

### Answer

The step is limited by the steepest direction, so the flat one advances very little each time.

## Limits

Real losses are not quadratic; momentum and rescaling help, as conjugate gradients do exactly here.

## Exercises

1. Steps needed when $A = I$ with $\eta = 1$?
2. Effect of rescaling $y$ by 5?

### Solutions

1. One.
2. $\kappa$ becomes 1.

## Summary

- Training speed is a matter of eigenvalue spread.
