# 14.1 A = SΛS⁻¹: change to the eigenvector basis

**Question.** In which basis is $\begin{bmatrix}4&1\\2&3\end{bmatrix}$ just a stretch?

**You need:** 13.2, 8.6. **You get:** diagonalisation.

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

% The square grid of side 1, after the 2 by 2 matrix A has moved it.
function transformed_grid(A, extent, color, width)
  if nargin < 2, extent = 3; end
  if nargin < 3, color = '#8c8c8c'; end
  if nargin < 4, width = 0.8; end
  for k = -extent:extent
    p = A * [k k; -extent extent];
    plot(p(1, :), p(2, :), 'Color', color, 'LineWidth', width); hold on
    p = A * [-extent extent; k k];
    plot(p(1, :), p(2, :), 'Color', color, 'LineWidth', width);
  end
end
```

```matlab
A = [4 1; 2 3]; S = [1 -1; 1 2];
figure('Position', [100 100 1000 500])
subplot(1, 2, 1), transformed_grid(S, 3, '#8c8c8c'), transformed_grid(A * S, 1, '#2a78d6'), axis equal, xlim([-8 8]), ylim([-8 8]), title('standard basis view')
subplot(1, 2, 2), transformed_grid(eye(2), 3, '#8c8c8c'), transformed_grid([5 0; 0 2], 1, '#2a78d6'), axis equal, xlim([-8 8]), ylim([-8 8]), title('eigenvector coordinates')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

Put independent eigenvectors in the columns of $S$. Then $AS = S\Lambda$, so

$$A = S\Lambda S^{-1}, \qquad \Lambda = \mathrm{diag}(\lambda_1, \dots, \lambda_n) \tag{1}$$

Read right to left: find the eigen-coordinates, stretch each, come back.

## Compute

```matlab
L = inv(S) * A * S;
fprintf('S^-1 A S =\n%s\n', showm(L))
```

```text
S^-1 A S =
[ 5  0 ]
[ 0  2 ]
```

## Check

```matlab
check(max(max(abs(L - diag([5 2])))) < 1e-12, 'diagonal')
disp('diagonal in the eigenvector basis')
```

```text
diagonal in the eigenvector basis
```

### Answer

In the basis $(1,1)$, $(-1,2)$: stretches by 5 and 2.

## Limits

It needs $n$ independent eigenvectors. Distinct eigenvalues guarantee them; repeated ones may not.

## Exercises

1. Is $S$ unique?
2. $\det A$ from (1)?

### Solutions

1. No: columns can be rescaled or reordered (with $\Lambda$).
2. $\prod \lambda_k$.

## Summary

- Diagonal means: the right basis.
