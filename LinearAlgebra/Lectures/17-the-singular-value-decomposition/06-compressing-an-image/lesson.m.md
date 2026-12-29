# 17.6 Compressing an image

**Question.** How many numbers are needed to keep a $64\times64$ picture at rank 8?

**You need:** 17.5. **You get:** low rank, visible.

## The picture

A drawn picture: a disc, a bar and a gradient.

```matlab
% Helpers of this lesson
function check(condition, what)
  if ~condition, error('check failed: %s', what); end
end

% Thin SVD with a fixed choice of signs: the largest component of each left singular vector is positive.
function [U, s, V] = svd_signed(A)
  [U, D, V] = svd(A, 'econ');
  s = diag(D)';
  for j = 1:numel(s)
    sizes = abs(U(:, j));
    lead = find(sizes >= max(sizes) - 1e-9, 1);
    if U(lead, j) < 0
      U(:, j) = -U(:, j);
      V(:, j) = -V(:, j);
    end
  end
end
```

```matlab
n = 64;
P = zeros(n, n);
for i = 0:n - 1
  for j = 0:n - 1
    P(i + 1, j + 1) = 0.3 * j / n;
    if (i - 22) ^ 2 + (j - 22) ^ 2 < 196, P(i + 1, j + 1) = 1; end
    if i > 42 && i < 52 && j > 8 && j < 56, P(i + 1, j + 1) = 0.7; end
  end
end
[U, S, V] = svd_signed(P);
keep = @(k) U(:, 1:k) * diag(S(1:k)) * V(:, 1:k)';
figure('Position', [100 100 1200 350])
ranks = [1 4 8 64];
for index = 1:4
  k = ranks(index);
  subplot(1, 4, index)
  imagesc([0.5 n - 0.5], [0.5 n - 0.5], flipud(keep(k)))
  axis xy, caxis([0 1]), colormap('viridis'), axis equal
  if k == n, title('full'), else, title(sprintf('rank %d', k)), end
end
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

Rank $k$ needs $k$ columns $u$, $k$ rows $v$ and $k$ numbers $\sigma$:

$$k(m + n + 1) \text{ numbers instead of } mn \tag{1}$$

## Compute

```matlab
total = sum(S .^ 2);
for k = [1 4 8 16]
  fprintf('rank %2d: %5d numbers, energy kept %.4f\n', k, k * (2 * n + 1), sum(S(1:k) .^ 2) / total)
end
```

```text
rank  1:   129 numbers, energy kept 0.8758
rank  4:   516 numbers, energy kept 0.9811
rank  8:  1032 numbers, energy kept 0.9979
rank 16:  2064 numbers, energy kept 1.0000
```

## Check

```matlab
R8 = keep(8);
err = sqrt(sum(sum((P - R8) .^ 2)));
check(abs(err - sqrt(sum(S(9:end) .^ 2))) < 1e-9, 'error from the dropped values')
check(8 * (2 * n + 1) == 1032, 'count')
fprintf('%d -> 1032 numbers\n', n * n)
```

```text
4096 -> 1032 numbers
```

### Answer

1032 instead of 4096.

## Limits

Real image formats use cosine transforms (19.8), which need no basis stored for each picture.

## Exercises

1. Rank of a picture made of vertical stripes?
2. At which $k$ does (1) stop saving, for this size?

### Solutions

1. 1.
2. Above $k = 4096/129 \approx 31$.

## Summary

- A few singular values often carry most of a picture.
