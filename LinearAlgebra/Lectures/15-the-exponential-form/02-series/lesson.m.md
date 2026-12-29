# 15.2 The series of the exponential

**Question.** How many terms of the series give $e^2$ to three decimals?

**You need:** 15.1. **You get:** the formula that also works for matrices.

## The picture

```matlab
% Helpers of this lesson
function check(condition, what)
  if ~condition, error('check failed: %s', what); end
end
```

```matlab
function s = partial(x, n)
  s = 0; term = 1;
  for k = 0:n
    s = s + term;
    term = term .* x / (k + 1);
  end
end

x = linspace(-3, 3, 121);
figure('Position', [100 100 700 450])
counts = [1 2 4]; colours = {'#8c8c8c', '#eb6834', '#1b9e5a'};
for k = 1:3
  plot(x, partial(x, counts(k)), 'Color', colours{k}, 'DisplayName', sprintf('up to x^%d', counts(k))), hold on
end
plot(x, exp(x), 'Color', '#000000', 'LineWidth', 2, 'DisplayName', 'e^x')
ylim([-3 15]), legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

The only power series with $f' = f$ and $f(0) = 1$:

$$e^x = \sum_{k=0}^\infty \frac{x^k}{k!} = 1 + x + \frac{x^2}{2} + \frac{x^3}{6} + \cdots \tag{1}$$

It converges for every $x$, because $k!$ beats $x^k$.

## Compute

```matlab
needed = 0;
while abs(partial(2, needed) - exp(2)) >= 5e-4, needed = needed + 1; end
for n = 0:2:needed
  fprintf('up to x^%d: %.5f\n', n, partial(2, n))
end
fprintf('highest power needed: %d\n', needed)
```

```text
up to x^0: 1.00000
up to x^2: 5.00000
up to x^4: 7.00000
up to x^6: 7.35556
up to x^8: 7.38730
highest power needed: 9
```

## Check

```matlab
check(needed == 9, 'nine')
check(abs(partial(2, 30) - exp(2)) < 1e-12, 'converges')
disp('ten terms')
```

```text
ten terms
```

### Answer

Ten terms, up to $x^9$.

## Limits

For large negative $x$ the terms are huge and cancel: the sum is useless in floating point. Compute $1/e^{|x|}$ instead.

## Exercises

1. The series of $e^{-x}$?
2. Differentiate (1) term by term.

### Solutions

1. Alternating signs.
2. Each term becomes the previous one.

## Summary

- $e^x = \sum x^k/k!$: only sums and products, so it applies to anything that can be multiplied.
