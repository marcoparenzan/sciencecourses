# 4.6 The matrix form Ax = b

**Question.** A café knows the totals of three orders. What does each item cost?

**You need:** 3.2, 4.2. **You get:** how to turn a problem into $Ax = b$, and what each part means.

## The picture

| Order | coffee | croissant | juice | total |
|---|---|---|---|---|
| 1 | 2 | 1 | 0 | 3.90 |
| 2 | 1 | 2 | 1 | 6.70 |
| 3 | 0 | 1 | 2 | 6.50 |

```matlab
% Helpers of this lesson
function check(condition, what)
  if ~condition, error('check failed: %s', what); end
end

function arrow3(v, color, label)
  if nargin < 3, label = ''; end
  quiver3(0, 0, 0, v(1), v(2), v(3), 0, 'Color', color, 'LineWidth', 2, 'DisplayName', label);
  hold on
end

% 3-D axes: a box of half side radius, seen from this direction.
function space(radius, elevation, azimuth)
  hold on
  view(azimuth + 90, elevation);
  xlim(radius * 4 / 3 * [-1 1]); ylim(radius * 4 / 3 * [-1 1]); zlim(radius * [-1 1]);
  grid on
end
```

```matlab
A = [2 1 0; 1 2 1; 0 1 2];
b = [3.90; 6.70; 6.50];

figure('Position', [100 100 700 600])
space(3, 20, -50)
arrow3(A(:, 1), '#2a78d6', 'coffee')
arrow3(A(:, 2), '#eb6834', 'croissant')
arrow3(A(:, 3), '#1b9e5a', 'juice')
legend('Location', 'northwest'), title('each item is an arrow: how much of it in each order')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$A x = b \tag{1}$$

| Part | Here |
|---|---|
| $A$, $m \times n$ | what each order contains: $m$ equations |
| $x$, $n$ numbers | the unknown prices |
| $b$, $m$ numbers | the totals |

A row of (1) is one order. A column of $A$ is one item across all orders.

## Compute

```matlab
x = A \ b;
fprintf('coffee %.2f, croissant %.2f, juice %.2f\n', x(1), x(2), x(3))
```

```text
coffee 1.20, croissant 1.50, juice 2.50
```

## Check

Recompute the bills, and price an order that was not used:

```matlab
bills = A * x;
fprintf('bills: [%.2f %.2f %.2f]\n', bills(1), bills(2), bills(3))
fprintf('one of each: %.2f\n', sum(x))
check(norm(A * x - b) < 1e-12, 'bills agree')
check(norm(x - [1.20; 1.50; 2.50]) < 1e-12, 'the prices of the answer')
```

```text
bills: [3.90 6.70 6.50]
one of each: 5.20
```

### Answer

Coffee 1.20, croissant 1.50, juice 2.50.

## Limits

Real data carry errors, and there are usually more orders than items; then there is no exact solution and we look for the closest one (10.6).

## Exercises

1. What happens if order 3 is order 1 plus order 2?
2. How many orders are needed at least for three prices?

### Solutions

1. It adds no information: the matrix is singular.
2. Three, and independent ones.

## Summary

- Unknowns in $x$, what multiplies them in $A$, results in $b$.
- Rows are equations, columns are the contribution of each unknown.
