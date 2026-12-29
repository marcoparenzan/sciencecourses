# 20.6 Conjugate gradients

**Question.** Can a symmetric positive definite system of size $n$ be solved in $n$ steps of multiplication?

**You need:** 16.5, 9.4. **You get:** the standard iterative method.

## The picture

Steepest descent zig-zags; conjugate gradients arrive in two steps in the plane.

```matlab
% Helpers of this lesson
function check(condition, what)
  if ~condition, error('check failed: %s', what); end
end
```

```matlab
function path = conjugate_gradients(M, rhs, begin, steps)
  path = begin;
  y = begin;
  r = rhs - M * y;
  d = r;
  for k = 1:steps
    if norm(r) <= 1e-12, break, end
    Md = M * d;
    a = (r' * r) / (d' * Md);
    y = y + a * d;
    path(:, end + 1) = y;
    following = r - a * Md;
    beta = (following' * following) / (r' * r);
    d = following + beta * d;
    r = following;
  end
end

function text = short(v)
  text = regexprep(sprintf('%.1E', v), 'E([+]|(-))0*', 'E$1');
end

A = [8 2; 2 1];
b = [0; 0];
start = [-1; 4];
steepest = start;
x = start;
for k = 1:8
  r = b - A * x;
  a = (r' * r) / (r' * A * r);
  x = x + a * r;
  steepest(:, end + 1) = x;
end
cg = conjugate_gradients(A, b, start, 2);
figure('Position', [100 100 600 600])
g = linspace(-3, 3, 60);
h = linspace(-2, 5, 60);
[u, v] = meshgrid(g, h);
contour(g, h, 4 * u .* u + 2 * u .* v + 0.5 * v .* v, [0.5 2 4 8 16 32], 'LineColor', '#8c8c8c'), hold on
plot(steepest(1, :), steepest(2, :), 'o-', 'Color', '#eb6834', 'DisplayName', 'steepest descent')
plot(cg(1, :), cg(2, :), 'o-', 'Color', '#2a78d6', 'LineWidth', 2, 'DisplayName', 'conjugate gradients')
legend('Location', 'northeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

Solving $Ax = b$ is minimising $\tfrac12x^\mathsf{T}Ax - b^\mathsf{T}x$. The directions are chosen **$A$-orthogonal**, $d_i^\mathsf{T}Ad_j = 0$, so each step never spoils the previous ones: at most $n$ steps.

## Compute

```matlab
rng(13)
n = 30;
B = randn(n, n)';
S = B' * B + 30 * eye(n);
rhs = randn(n, 1);
path = conjugate_gradients(S, rhs, zeros(n, 1), n);
fprintf('n = %d: %d steps, residual %s\n', n, size(path, 2) - 1, short(norm(rhs - S * path(:, end))))
```

```text
n = 30: 23 steps, residual 6.3E-13
```

## Check

```matlab
check(norm(cg(:, end)) < 1e-9, 'two steps in two dimensions')
check(norm(rhs - S * path(:, end)) < 1e-6, 'solved')
disp('only multiplications by A are needed')
```

```text
only multiplications by A are needed
```

### Answer

Yes, in exact arithmetic; in practice far fewer give a good answer.

## Limits

Positive definiteness is required, and rounding spoils the exact $n$-step property. Slow convergence is cured by preconditioning.

## Exercises

1. Steps when $A = cI$?
2. What does the method need of $A$?

### Solutions

1. One.
2. Only the ability to multiply by it.

## Summary

- Search directions orthogonal in the energy of $A$.
