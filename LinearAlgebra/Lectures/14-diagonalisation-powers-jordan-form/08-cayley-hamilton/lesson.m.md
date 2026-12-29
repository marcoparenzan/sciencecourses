# 14.8 Cayley-Hamilton

**Question.** Can $A^{-1}$ be written with $A$ and $I$ only?

**You need:** 13.2, 14.2. **You get:** a matrix satisfies its own polynomial.

## The picture

For a $2\times2$ matrix, $I$, $A$ and $A^2$ lie in one plane of the space of matrices: they are dependent.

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
A = [4 1; 2 3];
k = 0:5;
total = zeros(size(k));
for m = k, P = A^m; total(m + 1) = sum(P(:)); end
figure('Position', [100 100 700 400])
semilogy(k, total, 'o-', 'Color', '#2a78d6', 'DisplayName', 'sum of the entries of A^k')
xlabel('k'), legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

With $p(\lambda) = \det(\lambda I - A)$,

$$p(A) = 0 \tag{1}$$

Here $A^2 - 7A + 10I = 0$. Multiply by $A^{-1}$:

$$A^{-1} = \frac{7I - A}{10} \tag{2}$$

## Compute

```matlab
pA = A * A - 7 * A + 10 * eye(2);
fprintf('p(A) =\n%s\n', showm(pA))
inverse_of_a = 0.1 * (7 * eye(2) - A);
fprintf('(7I - A)/10 =\n%s\n', showm(inverse_of_a))
```

```text
p(A) =
[ 0  0 ]
[ 0  0 ]
(7I - A)/10 =
[  0.3  -0.1 ]
[ -0.2   0.4 ]
```

## Check

```matlab
check(max(abs(pA(:))) < 1e-12, 'p(A) = 0')
check(max(max(abs(inverse_of_a - inv(A)))) < 1e-12, 'inverse')
disp('inverse from the polynomial')
```

```text
inverse from the polynomial
```

### Answer

Yes: $A^{-1} = (7I - A)/10$.

## Limits

It needs a non-zero determinant, and is no way to invert large matrices.

## Exercises

1. $A^2$ in terms of $A$ and $I$?
2. Is $p(\lambda)$ always the smallest polynomial that kills $A$?

### Solutions

1. $7A - 10I$.
2. No: $2I$ is killed by $\lambda - 2$.

## Summary

- $A^n$ and beyond are combinations of $I, \dots, A^{n-1}$.
