# 7.5 Rank

**Question.** A 3×5 matrix: how many independent columns can it have at most? And independent rows?

**You need:** 7.3. **You get:** the most important number of a matrix.

## The picture

The image of the unit circle shows the rank of a 2×2 matrix:

```matlab
% Helpers of this lesson
function check(condition, what)
  if ~condition, error('check failed: %s', what); end
end
```

```matlab
t = linspace(0, 2 * pi, 200);
circle = [cos(t); sin(t)];
figure('Position', [100 100 1200 400])
matrices = {[2 1; 1 2], [1 2; 0.5 1], zeros(2)}; names = {'rank 2: ellipse', 'rank 1: segment', 'rank 0: point'};
for k = 1:3
  subplot(1, 3, k)
  p = matrices{k} * circle;
  plot(p(1, :), p(2, :), 'Color', '#2a78d6', 'LineWidth', 2), hold on
  if k == 3, plot(0, 0, 'o', 'Color', '#2a78d6'), end
  grid on, axis equal, xlim([-3 3]), ylim([-3 3]), title(names{k})
end
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

The **rank** $r$ is the number of pivots. It equals the dimension of the column space **and** of the row space:

$$r = \dim C(A) = \dim C(A^\mathsf{T}) \le \min(m, n) \tag{1}$$

For products: $\operatorname{rank}(AB) \le \min(\operatorname{rank}A, \operatorname{rank}B)$.

## Compute

```matlab
M = [1 0 0 1 2; 0 1 0 3 1; 0 0 1 1 1];
fprintf('rank of M: %d, of its transpose: %d\n', rank(M), rank(M'))
rng(9)
for k = 1:4
  fprintf('random 3x5: rank %d\n', rank(randn(3, 5)))
end
```

```text
rank of M: 3, of its transpose: 3
random 3x5: rank 3
random 3x5: rank 3
random 3x5: rank 3
random 3x5: rank 3
```

## Check

```matlab
check(rank(M) == 3 && rank(M') == 3, 'row rank = column rank')
P = [1 0; 0 0]; Q = [0 0; 0 1];
fprintf('rank P %d, rank Q %d, rank PQ %d\n', rank(P), rank(Q), rank(P * Q))
check(rank(P * Q) == 0, 'the rank of a product can drop')
```

```text
rank P 1, rank Q 1, rank PQ 0
```

### Answer

Three of each: rows and columns always have the same number.

## Limits

A random matrix has full rank; data that should be of low rank look full because of noise (17.5).

## Exercises

1. What is the rank of $uv^\mathsf{T}$ with $u, v \ne 0$?
2. When is a square matrix invertible?

### Solutions

1. 1.
2. When the rank equals $n$.

## Summary

- Rank: pivots, independent columns, independent rows.
- Multiplying cannot raise it.
