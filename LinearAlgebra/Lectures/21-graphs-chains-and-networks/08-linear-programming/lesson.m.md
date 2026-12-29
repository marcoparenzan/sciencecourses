# 21.8 Linear programming: corners of a polytope

**Question.** Maximise $3x + 2y$ with $x + y \le 4$, $x \le 3$, $y \le 3$, $x, y \ge 0$.

**You need:** 4.1, 5.3. **You get:** optimisation over linear constraints.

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
```

```matlab
figure('Position', [100 100 700 600])
fill([0 3 3 1 0], [0 0 1 3 3], '#2a78d6', 'FaceAlpha', 0.25, 'DisplayName', 'allowed region'), hold on
s = linspace(-0.5, 4.5, 2);
for level = [3 7 11]
  plot(s, (level - 3 * s) / 2, '--', 'Color', '#8c8c8c')
end
plot(3, 1, 'o', 'Color', '#000000', 'MarkerSize', 10, 'DisplayName', 'optimum')
xlim([-0.5 4.5]), ylim([-0.5 4]), grid on, legend('Location', 'northeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$\max c^\mathsf{T}x \quad \text{subject to} \quad Ax \le b \tag{1}$$

The allowed set is a polytope. A linear function reaches its maximum at a **corner**, where $n$ constraints are equalities: solve those $n$ equations.

## Compute

```matlab
A = [1 1; 1 0; 0 1; -1 0; 0 -1];
b = [4; 3; 3; 0; 0];
corners = [];
for i = 1:5
  for j = i + 1:5
    M = A([i j], :);
    if abs(det(M)) < 1e-9, continue, end
    p = M \ b([i j]);
    if all(A * p <= b + 1e-9), corners(:, end + 1) = p; end
  end
end
for p = corners
  fprintf('corner %s: value %s\n', show(p, 1), num(3 * p(1) + 2 * p(2), 1))
end
```

```text
corner [3 1]: value 11
corner [1 3]: value 9
corner [3 0]: value 9
corner [0 3]: value 6
corner [0 0]: value 0
```

## Check

```matlab
[~, k] = max([3 2] * corners);
best = corners(:, k);
check(abs(best(1) - 3) < 1e-9 && abs(best(2) - 1) < 1e-9, '(3, 1)')
disp('value 11')
```

```text
value 11
```

### Answer

At $(3, 1)$, with value 11.

## Limits

Trying all corners grows exponentially; the simplex method walks from corner to better corner.

## Exercises

1. What if the objective is $x + y$?
2. What if no point satisfies all constraints?

### Solutions

1. A whole edge is optimal.
2. The problem is infeasible.

## Summary

- Linear goals over linear limits end at corners.
