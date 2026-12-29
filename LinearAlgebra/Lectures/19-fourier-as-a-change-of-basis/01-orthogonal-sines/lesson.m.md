# 19.1 Sines and cosines as orthogonal directions

**Question.** Are $\sin x$ and $\sin 2x$ at right angles?

**You need:** 9.8, 6.1. **You get:** functions as perpendicular arrows.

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

% The integral of f from a to b by Simpson's rule.
function s = simpson(f, a, b)
  steps = 2000;
  y = f(linspace(a, b, steps + 1));
  s = (y(1) + y(end) + 4 * sum(y(2:2:end-1)) + 2 * sum(y(3:2:end-2))) * (b - a) / steps / 3;
end
```

```matlab
x = linspace(0, 2 * pi, 400);
figure('Position', [100 100 800 450])
plot(x, sin(x), 'Color', '#2a78d6', 'DisplayName', 'sin x'), hold on
plot(x, sin(2 * x), 'Color', '#eb6834', 'DisplayName', 'sin 2x')
product = sin(x) .* sin(2 * x);
fill([x fliplr(x)], [product 0 * x], '#8c8c8c', 'FaceAlpha', 0.4)
legend('Location', 'northeast'), title('the areas of the product cancel')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

With $\langle f, g\rangle = \int_0^{2\pi} fg\,dx$, the functions $1, \cos kx, \sin kx$ are mutually orthogonal:

$$\langle \sin mx, \sin nx\rangle = \pi\,\delta_{mn} \quad (m, n \ge 1) \tag{1}$$

## Compute

```matlab
product_of = @(m, n) simpson(@(v) sin(m * v) .* sin(n * v), 0, 2 * pi);
fprintf('<sin x, sin 2x> = %s\n', num(product_of(1, 2), 8))
fprintf('<sin x, sin x> = %s\n', num(product_of(1, 1), 8))
```

```text
<sin x, sin 2x> = 0
<sin x, sin x> = 3.14159265
```

## Check

```matlab
for m = 1:4
  for n = 1:4
    check(abs(product_of(m, n) - pi * (m == n)) < 1e-6, 'orthogonality')
  end
end
disp('a set of perpendicular directions')
```

```text
a set of perpendicular directions
```

### Answer

Yes: the integral of their product is zero.

## Limits

Orthogonality depends on the interval: on $[0, 1]$ these two are not orthogonal.

## Exercises

1. Length of $\sin x$?
2. $\langle 1, \cos x\rangle$?

### Solutions

1. $\sqrt\pi$.
2. 0.

## Summary

- Waves of different frequency are perpendicular.
