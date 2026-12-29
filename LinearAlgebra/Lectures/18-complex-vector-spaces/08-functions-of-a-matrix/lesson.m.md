# 18.8 Functions of a matrix

**Question.** What is the square root of $\begin{bmatrix}5&4\\4&5\end{bmatrix}$?

**You need:** 18.5, 14.2. **You get:** $f(A)$ for any function $f$.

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
% f of a symmetric matrix, through its eigenvalues
function F = of_matrix(A, f)
  [Q, D] = eig(A);
  F = Q * diag(f(diag(D))) * Q';
end

A = [5 4; 4 5];
R = of_matrix(A, @sqrt);
t = linspace(0, 2 * pi, 200);
figure('Position', [100 100 600 600])
matrices = {eye(2), R, A};
colours = {'#8c8c8c', '#2a78d6', '#eb6834'};
names = {'circle', 'sqrt(A)', 'A'};
for k = 1:3
  image_of = matrices{k} * [cos(t); sin(t)];
  plot(image_of(1, :), image_of(2, :), 'Color', colours{k}, 'LineWidth', 2, 'DisplayName', names{k}), hold on
end
axis equal, grid on, legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

For normal $A = U\Lambda U^\dagger$:

$$f(A) = U f(\Lambda) U^\dagger = \sum_k f(\lambda_k) P_k \tag{1}$$

## Compute

```matlab
fprintf('sqrt(A) =\n%s\n', showm(R))
fprintf('log(A) =\n%s\n', showm(of_matrix(A, @log)))
```

```text
sqrt(A) =
[ 2  1 ]
[ 1  2 ]
log(A) =
[ 1.0986  1.0986 ]
[ 1.0986  1.0986 ]
```

## Check

```matlab
check(max(max(abs(R * R - A))) < 1e-9, 'R R = A')
check(max(max(abs(R - [2 1; 1 2]))) < 1e-9, '2 1; 1 2')
check(max(max(abs(expm(of_matrix(A, @log)) - A))) < 1e-9, 'exp of log')
disp('functions act on eigenvalues')
```

```text
functions act on eigenvalues
```

### Answer

$\begin{bmatrix}2&1\\1&2\end{bmatrix}$.

## Limits

There are three other symmetric square roots (other signs); this is the positive one. For non-normal matrices the definition needs more care.

## Exercises

1. $\log$ of a matrix with a zero eigenvalue?
2. $\cos^2A + \sin^2 A$?

### Solutions

1. Not defined.
2. $I$.

## Summary

- Apply $f$ to the eigenvalues, keep the eigenvectors.
