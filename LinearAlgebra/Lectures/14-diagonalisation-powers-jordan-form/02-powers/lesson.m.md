# 14.2 Powers of a matrix

**Question.** What is $\begin{bmatrix}4&1\\2&3\end{bmatrix}^{10}$, without nine multiplications?

**You need:** 14.1. **You get:** powers through eigenvalues.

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
k = 1:10;
entry = zeros(size(k));
for m = k, P = A^m; entry(m) = P(1, 1); end
figure('Position', [100 100 700 450])
semilogy(k, entry, 'Color', '#2a78d6', 'LineWidth', 2, 'DisplayName', 'entry of A^k'), hold on
semilogy(k, 5.^k, '--', 'Color', '#8c8c8c', 'DisplayName', '5^k')
xlabel('k'), legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

The inner factors cancel:

$$A^k = S\Lambda^k S^{-1} \tag{1}$$

Only the eigenvalues are raised to the power. The largest soon dominates.

## Compute

```matlab
S = [1 -1; 1 2];
L = diag([5^10 2^10]);
via_eigen = S * L * inv(S);
fprintf('S L^10 S^-1 =\n%s\n', showm(via_eigen, 0))
fprintf('A^10 =\n%s\n', showm(A^10, 0))
```

```text
S L^10 S^-1 =
[ 6510758  3254867 ]
[ 6509734  3255891 ]
A^10 =
[ 6510758  3254867 ]
[ 6509734  3255891 ]
```

## Check

```matlab
P = A^10;
check(max(max(abs(via_eigen - P))) < 1e-6, 'same matrix')
check(P(1, 1) == 6510758, 'first entry')
disp('powers from eigenvalues')
```

```text
powers from eigenvalues
```

### Answer

The entry top left is 6510758; the whole matrix is $S\,\mathrm{diag}(5^{10}, 2^{10})\,S^{-1}$.

## Limits

For exact integers, repeated squaring is safer than floating eigenvalues.

## Exercises

1. $A^{-1}$ from (1)?
2. A square root of $A$?

### Solutions

1. $S\Lambda^{-1}S^{-1}$.
2. $S\sqrt{\Lambda}S^{-1}$.

## Summary

- Powers, inverses and roots act on the eigenvalues.
