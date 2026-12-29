# 22.4 Regularised least squares

**Question.** A polynomial of degree 9 goes through 10 noisy points and oscillates wildly. How can it be tamed?

**You need:** 10.8, 17.7. **You get:** ridge regression.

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
function A = design(t)
  A = t(:) .^ (0:9);
end

rng(18)
x = linspace(0, 1, 10)';
y = zeros(10, 1);
for i = 1:10, y(i) = sin(2 * pi * x(i)) + 0.2 * randn(); end
A = design(x);
fit = @(lambda) (A' * A + lambda * eye(10)) \ (A' * y);
fine = linspace(0, 1, 200)';
figure('Position', [100 100 800 450])
plot(x, y, 'o', 'Color', '#000000', 'DisplayName', 'data'), hold on
plot(fine, design(fine) * (A \ y), 'Color', '#eb6834', 'DisplayName', 'no penalty')
plot(fine, design(fine) * fit(1e-4), 'Color', '#2a78d6', 'LineWidth', 2, 'DisplayName', 'λ = 0.0001')
plot(fine, sin(2 * pi * fine), '--', 'Color', '#8c8c8c', 'DisplayName', 'truth')
ylim([-2.2 2.2]), legend('Location', 'northeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$\min_x |Ax - b|^2 + \lambda|x|^2 \quad\Longrightarrow\quad (A^\mathsf{T}A + \lambda I)x = A^\mathsf{T}b \tag{1}$$

In SVD terms each direction is damped by $\sigma^2/(\sigma^2+\lambda)$: the weak ones, which carry the noise, almost vanish.

## Compute

```matlab
free = A \ y;
ridge = fit(1e-4);
fprintf('size of the coefficients: free %s, ridge %s\n', num(norm(free), 1), num(norm(ridge), 2))
off = @(c) sqrt(mean((design(fine) * c - sin(2 * pi * fine)) .^ 2));
fprintf('distance from the truth: free %s, ridge %s\n', num(off(free), 3), num(off(ridge), 3))
```

```text
size of the coefficients: free 1479709, ridge 19.15
distance from the truth: free 1.002, ridge 0.141
```

## Check

```matlab
check(norm(ridge) < norm(free) / 10 && off(ridge) < off(free), 'smaller and closer')
disp('a little bias, much less variance')
```

```text
a little bias, much less variance
```

### Answer

By penalising large coefficients.

## Limits

$\lambda$ must be chosen, usually on data kept aside.

## Exercises

1. $\lambda \to \infty$?
2. Is (1) always solvable for $\lambda > 0$?

### Solutions

1. $x \to 0$.
2. Yes: positive definite.

## Summary

- Penalties trade exactness for robustness.
