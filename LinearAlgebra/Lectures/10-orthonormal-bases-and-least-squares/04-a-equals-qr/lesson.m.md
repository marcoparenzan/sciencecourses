# 10.4 A = QR

**Question.** What matrix connects the vectors of 10.3 before and after?

**You need:** 10.3, 5.6. **You get:** the second great factorisation.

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

% An orthonormal basis of the column space: Gram-Schmidt, applied twice, on the pivot columns.
function Q = gram_basis(A)
  [~, pivots] = rref(A);
  Q = [];
  for j = pivots
    v = A(:, j);
    for again = 1:2
      for k = 1:size(Q, 2), v = v - (Q(:, k)' * v) * Q(:, k); end
    end
    Q = [Q v / norm(v)];
  end
end
```

```matlab
A = [1 1 0; 1 0 1; 0 1 1];
Q = gram_basis(A);
R = Q' * A;
figure('Position', [100 100 1200 380])
matrices = {A, Q, R}; names = {'A', 'Q: orthonormal', 'R: triangular'};
for k = 1:3
  M = matrices{k};
  subplot(1, 3, k)
  imagesc([0.5 2.5], [0.5 2.5], flipud(M)), axis xy, caxis([-2 2]), colormap('viridis'), hold on
  for i = 1:3
    for j = 1:3
      if abs(M(i, j)) < 1e-12, label = '0'; else, label = num(M(i, j), 2); end
      text(j - 1 + 0.2, 2.45 - (i - 1), label)
    end
  end
  title(names{k})
end
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

The $k$-th input uses only the first $k$ of the $q$'s:

$$A = QR, \qquad R = Q^\mathsf{T}A \ \text{upper triangular} \tag{1}$$

with $r_{ij} = q_i \cdot a_j$. Then the normal equations become easy:

$$R\hat x = Q^\mathsf{T}b \tag{2}$$

## Compute

```matlab
clean = R; clean(abs(R) < 1e-12) = 0;
fprintf('Q =\n%s\nR =\n%s\n', showm(Q), showm(clean))
```

```text
Q =
[ 0.7071   0.4082  -0.5774 ]
[ 0.7071  -0.4082   0.5774 ]
[      0   0.8165   0.5774 ]
R =
[ 1.4142  0.7071  0.7071 ]
[      0  1.2247  0.4082 ]
[      0       0  1.1547 ]
```

## Check

```matlab
check(max(max(abs(Q * R - A))) < 1e-12, 'Q R = A')
check(abs(R(2, 1)) < 1e-12 && abs(R(3, 1)) < 1e-12 && abs(R(3, 2)) < 1e-12, 'triangular')
fprintf('r11 = %s, r22 = %s, r33 = %s\n', num(R(1, 1)), num(R(2, 2)), num(R(3, 3)))
```

```text
r11 = 1.4142, r22 = 1.2247, r33 = 1.1547
```

### Answer

The upper triangular $R = Q^\mathsf{T}A$: $A = QR$.

## Limits

Some libraries return $R$ with negative diagonal entries and the matching columns of $Q$ reversed: both are valid.

## Exercises

1. What is $\lvert\det A\rvert$ in terms of $R$?
2. Why does (2) follow?

### Solutions

1. The product of the absolute diagonal entries.
2. $A^\mathsf{T}A = R^\mathsf{T}R$.

## Summary

- Gram-Schmidt is the factorisation $A = QR$.
