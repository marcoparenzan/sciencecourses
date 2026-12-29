# 20.3 Why pivoting matters

**Question.** Solve $10^{-20}x + y = 1$, $x + y = 2$ by elimination. What can go wrong?

**You need:** 5.4, 20.1. **You get:** the reason for row exchanges.

## The picture

The two lines cross at a good angle: the problem is well conditioned.

```matlab
% Helpers of this lesson
function check(condition, what)
  if ~condition, error('check failed: %s', what); end
end
```

```matlab
figure('Position', [100 100 600 500])
x = linspace(0, 2, 2);
plot(x, 1 - 1e-20 * x, 'Color', '#2a78d6', 'LineWidth', 2, 'DisplayName', '1e-20 x + y = 1'), hold on
plot(x, 2 - x, 'Color', '#eb6834', 'LineWidth', 2, 'DisplayName', 'x + y = 2')
axis equal, grid on, legend('Location', 'northeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

Without exchange the multiplier is $10^{20}$, and row 2 becomes $(1 - 10^{20})y = 2 - 10^{20}$. In floating point the 1 and the 2 vanish. **Partial pivoting** takes the largest entry of the column as pivot, so every multiplier is at most 1.

## Compute

```matlab
tiny = 1e-20;
m = 1 / tiny;
y = (2 - m * 1) / (1 - m * 1);
x_bad = (1 - y) / tiny;
fprintf('without exchange: x = %.15g, y = %.15g\n', x_bad, y)
good = [tiny 1; 1 1] \ [1; 2];
fprintf('with exchange:    x = %.15g, y = %.15g\n', good(1), good(2))
```

```text
without exchange: x = 0, y = 1
with exchange:    x = 1, y = 1
```

## Check

```matlab
check(x_bad == 0 && y == 1, 'x completely wrong')
check(abs(good(1) - 1) < 1e-12 && abs(good(2) - 1) < 1e-12, 'x = 1, y = 1')
disp('the library pivots')
```

```text
the library pivots
```

### Answer

A tiny pivot wipes out the other equation: $x$ comes out 0 instead of 1.

## Limits

Partial pivoting is very good in practice, but there are contrived matrices where it still grows errors.

## Exercises

1. Largest multiplier with partial pivoting?
2. Do positive definite matrices need exchanges?

### Solutions

1. 1.
2. No.

## Summary

- Small pivots are dangerous; exchange rows.
