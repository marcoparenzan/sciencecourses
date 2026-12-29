# 10.9 Orthogonal polynomials

**Question.** Which parabola is closest to $e^x$ on the whole interval $[-1,1]$?

**You need:** 9.8, 10.3. **You get:** Gram-Schmidt on functions.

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

% A number as 1.23E-4, with at most two decimals.
function s = sci(x)
  parts = strsplit(sprintf('%.2E', x), 'E');
  s = sprintf('%sE%+d', regexprep(parts{1}, '\.?0+$', ''), str2double(parts{2}));
end

% The integral of f from a to b by Simpson's rule.
function s = simpson(f, a, b)
  steps = 2000;
  y = f(linspace(a, b, steps + 1));
  s = (y(1) + y(end) + 4 * sum(y(2:2:end-1)) + 2 * sum(y(3:2:end-2))) * (b - a) / steps / 3;
end
```

```matlab
P = {@(x) ones(size(x)), @(x) x, @(x) x .* x - 1/3};
function s = product_of(f, g)
  s = simpson(@(x) f(x) .* g(x), -1, 1);
end

c = zeros(1, 3);
for k = 1:3, c(k) = product_of(@exp, P{k}) / product_of(P{k}, P{k}); end
best = @(x) c(1) + c(2) * x + c(3) * (x .* x - 1/3);

t = linspace(-1, 1, 200);
figure('Position', [100 100 1000 400])
subplot(1, 2, 1)
colours = {'#2a78d6', '#eb6834', '#1b9e5a'};
for k = 1:3
  p = P{k};
  plot(t, p(t), 'Color', colours{k}, 'LineWidth', 2), hold on
end
grid on, title('orthogonal on [-1, 1]')
subplot(1, 2, 2), plot(t, exp(t), 'Color', '#000000', 'LineWidth', 2, 'DisplayName', 'exp'), hold on, plot(t, best(t), '--', 'Color', '#2a78d6', 'LineWidth', 2, 'DisplayName', 'best parabola'), grid on, legend('Location', 'northwest'), title('closest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

With $\langle f,g\rangle = \int_{-1}^1 fg$, Gram-Schmidt on $1, x, x^2$ gives the **Legendre** polynomials $1,\ x,\ x^2 - \tfrac13$. Being orthogonal, each coefficient is found alone:

$$c_k = \frac{\langle f, p_k\rangle}{\langle p_k, p_k\rangle} \tag{1}$$

## Compute

```matlab
fprintf('c = %s\n', show(c, 4))
fprintf('<1, x^2 - 1/3> = %s\n', sci(product_of(P{1}, P{3})))
```

```text
c = [1.1752 1.1036 0.5367]
<1, x^2 - 1/3> = -6.04E-17
```

## Check

The error is orthogonal to all three, and Taylor's parabola is worse:

```matlab
error_of = @(x) exp(x) - best(x);
for k = 1:3
  check(abs(product_of(error_of, P{k})) < 1e-9, 'orthogonal error')
end
mine = sqrt(product_of(error_of, error_of));
taylor = @(x) exp(x) - (1 + x + x .* x / 2);
other = sqrt(product_of(taylor, taylor));
fprintf('error: best %s, Taylor %s\n', num(mine), num(other))
check(mine < other, 'best is better')
```

```text
error: best 0.038, Taylor 0.0948
```

### Answer

$c_0 + c_1 x + c_2(x^2 - \tfrac13)$ with $c \approx (1.1752, 1.1036, 0.5367)$.

## Limits

"Closest" depends on the inner product: with another weight we get other polynomials (Chebyshev among them).

## Exercises

1. What is the next Legendre polynomial?
2. Why do the lower coefficients not change when the degree grows?

### Solutions

1. $x^3 - \tfrac35 x$.
2. Because of orthogonality.

## Summary

- Functions have projections.
- With an orthogonal basis each coefficient is independent.
