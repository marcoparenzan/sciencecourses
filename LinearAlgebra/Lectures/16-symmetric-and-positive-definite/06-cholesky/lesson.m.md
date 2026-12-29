# 16.6 Cholesky factorisation

**Question.** What is the "square root" $L$ of $\begin{bmatrix}4&2\\2&3\end{bmatrix}$ with $LL^\mathsf{T}$?

**You need:** 16.5, 5.6. **You get:** the fast factorisation for positive definite matrices.

## The picture

$L$ turns round noise into noise with covariance $A$.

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

% A matrix, one row per line, with the columns aligned.
function s = showm(A, digits)
  if nargin < 2, digits = 4; end
  if size(A, 2) == 0, s = '[no columns]'; return, end
  width = zeros(1, size(A, 2));
  for i = 1:size(A, 1)
    for j = 1:size(A, 2), width(j) = max(width(j), length(num(A(i, j), digits))); end
  end
  s = '';
  for i = 1:size(A, 1)
    if i > 1, s = [s sprintf('\n')]; end
    s = [s '['];
    for j = 1:size(A, 2)
      t = num(A(i, j), digits);
      s = [s ' ' repmat(' ', 1, width(j) - length(t) + (j > 1)) t];
    end
    s = [s ' ]'];
  end
end
```

```matlab
A = [4 2; 2 3];
L = chol(A, 'lower');
rng(4)
cloud = randn(2, 300);
shaped = L * cloud;
figure('Position', [100 100 1000 500])
subplot(1, 2, 1), plot(cloud(1, :), cloud(2, :), 'o', 'Color', '#8c8c8c', 'MarkerSize', 3), axis equal, xlim([-7 7]), ylim([-7 7]), title('z')
subplot(1, 2, 2), plot(shaped(1, :), shaped(2, :), 'o', 'Color', '#2a78d6', 'MarkerSize', 3), axis equal, xlim([-7 7]), ylim([-7 7]), title('L z')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$A = LL^\mathsf{T}, \qquad L \text{ lower triangular with positive diagonal} \tag{1}$$

It is elimination that uses the symmetry, at half the cost.

## Compute

```matlab
fprintf('L =\n%s\n', showm(L))
```

```text
L =
[ 2       0 ]
[ 1  1.4142 ]
```

## Check

```matlab
check(abs(L(1, 1) - 2) < 1e-12 && abs(L(2, 1) - 1) < 1e-12 && abs(L(2, 2) - sqrt(2)) < 1e-12, 'entries')
check(max(max(abs(L * L' - A))) < 1e-12, 'product')
disp('factored')
```

```text
factored
```

### Answer

$L = \begin{bmatrix}2&0\\1&\sqrt2\end{bmatrix}$.

## Limits

It fails, usefully, when the matrix is not positive definite.

## Exercises

1. $\det A$ from $L$?
2. Cholesky of $\mathrm{diag}(9, 16)$?

### Solutions

1. The square of the product of the diagonal: 8.
2. $\mathrm{diag}(3,4)$.

## Summary

- Positive definite matrices have triangular square roots.
