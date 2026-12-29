# 15.1 e^x: the quantity that grows at its own rate

**Question.** Money grows at 100 % a year, credited more and more often. What is the limit after one year?

**You need:** 14.2. **You get:** the number $e$ and the function $e^x$.

## The picture

```matlab
% Helpers of this lesson
function check(condition, what)
  if ~condition, error('check failed: %s', what); end
end
```

```matlab
t = linspace(0, 1, 101);
figure('Position', [100 100 700 450])
counts = [1 4 100]; colours = {'#8c8c8c', '#eb6834', '#2a78d6'};
for k = 1:3
  n = counts(k);
  plot(t, (1 + 1.0 / n) .^ floor(t * n + 1e-9), 'Color', colours{k}, 'LineWidth', 2, 'DisplayName', sprintf('%d times a year', n)), hold on
end
plot(t, exp(t), '--', 'Color', '#000000', 'DisplayName', 'e^t')
xlabel('years'), legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$n$ small steps of size $x/n$:

$$e^x = \lim_{n\to\infty}\Big(1 + \frac{x}{n}\Big)^n \tag{1}$$

The result satisfies

$$\frac{d}{dx}e^x = e^x, \qquad e^0 = 1, \qquad e^{a+b} = e^a e^b \tag{2}$$

The first two determine the function.

## Compute

```matlab
for n = [1 12 365 1000000]
  fprintf('n = %7d: %.6f\n', n, (1 + 1.0 / n)^n)
end
fprintf('e = %.6f\n', exp(1))
```

```text
n =       1: 2.000000
n =      12: 2.613035
n =     365: 2.714567
n = 1000000: 2.718280
e = 2.718282
```

## Check

```matlab
check(abs((1 + 1e-6)^1e6 - exp(1)) < 1e-5, 'limit')
check(abs((exp(1 + 1e-6) - exp(1)) / 1e-6 - exp(1)) < 1e-4, 'its own derivative')
disp('e = 2.71828...')
```

```text
e = 2.71828...
```

### Answer

$e \approx 2.71828$.

## Limits

The limit converges slowly: with $n = 10^6$ only about five digits are right.

## Exercises

1. Which function solves $y' = 3y$, $y(0) = 2$?
2. $e^{\ln 5}$?

### Solutions

1. $2e^{3x}$.
2. 5.

## Summary

- $e^x$ is growth at a rate equal to the size.
