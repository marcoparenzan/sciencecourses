# 11.6 det(AB) = det A · det B

**Question.** $A$ enlarges areas 5 times, $B$ twice. What does $AB$ do, and $A^{-1}$?

**You need:** 3.1, 11.1. **You get:** the multiplication rule.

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
```

```matlab
A = [2 1; 1 3]; B = [1 1; 0 2];
square = [0 1 1 0; 0 0 1 1];
figure('Position', [100 100 1200 400])
matrices = {eye(2), B, A * B}; names = {'area 1', 'after B: area 2', 'then A: area 10'};
for k = 1:3
  subplot(1, 3, k)
  image_of = matrices{k} * square;
  fill(image_of(1, :), image_of(2, :), '#2a78d6', 'FaceAlpha', 0.5)
  grid on, axis equal, xlim([-1 8]), ylim([-1 8]), title(names{k})
end
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

One movement after another multiplies the area factors:

$$\det(AB) = \det A\,\det B \tag{1}$$

Hence $\det A^{-1} = 1/\det A$, $\det A^k = (\det A)^k$. Also $\det A^\mathsf{T} = \det A$.

## Compute

```matlab
fprintf('det A = %s, det B = %s, det AB = %s\n', num(det(A), 2), num(det(B), 2), num(det(A * B), 2))
fprintf('det A^-1 = %s, det A^T = %s\n', num(det(inv(A)), 2), num(det(A'), 2))
```

```text
det A = 5, det B = 2, det AB = 10
det A^-1 = 0.2, det A^T = 5
```

## Check

```matlab
rng(12)
for k = 1:100
  M = randn(3); N = randn(3);
  check(abs(det(M * N) - det(M) * det(N)) < 1e-8 * (1 + abs(det(M) * det(N))), 'product rule')
end
check(abs(det(A * B) - 10) < 1e-12 && abs(det(inv(A)) - 0.2) < 1e-12, '10 and 0.2')
```

### Answer

$AB$ enlarges 10 times; $A^{-1}$ shrinks to $1/5$.

## Limits

There is no such rule for sums.

## Exercises

1. What are the possible determinants of an orthogonal matrix?
2. Of a matrix with $P^2 = P$?

### Solutions

1. $\pm1$.
2. 0 or 1.

## Summary

- Determinants multiply.
- Similar matrices have the same one.
