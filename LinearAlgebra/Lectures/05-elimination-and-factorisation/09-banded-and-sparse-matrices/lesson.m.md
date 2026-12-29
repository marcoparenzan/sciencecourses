# 5.9 Banded and sparse matrices

**Question.** A matrix of size 100000 with three diagonals: can a small computer solve it?

**You need:** 5.6, 5.8. **You get:** what structure saves.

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
n = 12;
A = 2 * eye(n) - diag(ones(n - 1, 1), 1) - diag(ones(n - 1, 1), -1);
U = A;
for k = 1:n-1
  m = U(k + 1, k) / U(k, k);
  U(k + 1, k:n) = U(k + 1, k:n) - m * U(k, k:n);
end

figure('Position', [100 100 1200 400])
matrices = {A, U, inv(A)}; names = {'A', 'U: still a band', 'the inverse: full'};
for k = 1:3
  subplot(1, 3, k)
  P = double(abs(matrices{k}) > 1e-12);
  imagesc([0.5 n-0.5], [0.5 n-0.5], flipud(P)), axis xy, colormap('viridis')
  if k == 3, caxis([0 1]), end
  title(names{k})
end
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

For a tridiagonal matrix each step touches one row and two numbers: the cost is about $3n$ instead of $n^3/3$, and $3n$ numbers of memory instead of $n^2$.

## Compute

The equations $-x_{i-1} + 2x_i - x_{i+1} = 1$, with zero at both ends, for 100000 unknowns:

```matlab
function x = tridiagonal(count)
  d = 2 * ones(1, count); r = ones(1, count);
  for i = 2:count
    m = -1 / d(i - 1);
    d(i) = d(i) - m * -1;
    r(i) = r(i) - m * r(i - 1);
  end
  x = zeros(1, count);
  x(count) = r(count) / d(count);
  for i = count-1:-1:1
    x(i) = (r(i) + x(i + 1)) / d(i);
  end
end

big = tridiagonal(100000);
fprintf('x[0] = %.0f, x in the middle = %.0f\n', big(1), big(50000))
```

```text
x[0] = 50000, x in the middle = 1250025000
```

## Check

The exact solution is $x_i = i\,(n+1-i)/2$:

```matlab
small = tridiagonal(100);
for i = 1:100
  check(abs(small(i) - i * (101 - i) / 2) < 1e-8, 'formula')
end
fprintf('x[0] = %s, x[49] = %s\n', num(small(1)), num(small(50)))
```

```text
x[0] = 50, x[49] = 1275
```

### Answer

Yes, at once: a few hundred thousand operations.

## Limits

A general sparse matrix can **fill in** during elimination. Reordering the unknowns reduces it; very large problems use iterations (20.5).

## Exercises

1. Why must one never form the inverse of a sparse matrix?
2. How many non-zeros has the 100000 matrix?

### Solutions

1. It is usually full.
2. $3n - 2 = 299998$.

## Summary

- Banded matrices are solved in linear time.
- The factors stay sparse; the inverse does not.
