# 13.2 The characteristic polynomial

**Question.** What are the eigenvalues of $\begin{bmatrix}4&1\\2&3\end{bmatrix}$?

**You need:** 13.1, 11.2, 12.7. **You get:** eigenvalues as roots.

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

function s = show(v, digits)
  s = '[';
  for k = 1:numel(v)
    if k > 1, s = [s ' ']; end
    if nargin < 2          % four decimals, or at most this many
      t = sprintf('%.4f', v(k) + 0);
      if strcmp(t, '-0.0000'), t = '0.0000'; end
    else
      t = num(v(k), digits);
    end
    s = [s t];
  end
  s = [s ']'];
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

% A basis of the null space: one column for each free variable, which is 1 while the other free ones are 0.
function N = special_solutions(A)
  [R, pivots] = rref(A);
  free = [];
  for c = 1:size(A, 2)
    if ~any(pivots == c), free = [free c]; end
  end
  N = zeros(size(A, 2), numel(free));
  for k = 1:numel(free)
    N(free(k), k) = 1;
    for i = 1:numel(pivots), N(pivots(i), k) = -R(i, free(k)); end
  end
end

% A complex number as a+bi, or a list of them, with at most this many decimals.
function s = cx(z, digits)
  if nargin < 2, digits = 4; end
  if numel(z) > 1
    s = '[';
    for k = 1:numel(z)
      if k > 1, s = [s '  ']; end
      s = [s cx(z(k), digits)];
    end
    s = [s ']'];
    return
  end
  re = num(real(z), digits); im = num(imag(z), digits);
  if strcmp(im, '0'), s = re; return, end
  if strcmp(im, '1'), unit = 'i'; elseif strcmp(im, '-1'), unit = '-i'; else, unit = [im 'i']; end
  if strcmp(re, '0'), s = unit; elseif unit(1) == '-', s = [re unit]; else, s = [re '+' unit]; end
end
```

```matlab
A = [4 1; 2 3];
t = linspace(0, 7, 141);
d = zeros(size(t));
for k = 1:numel(t), d(k) = det(A - t(k) * eye(2)); end
figure('Position', [100 100 700 450])
plot(t, d, 'Color', '#2a78d6', 'LineWidth', 2, 'DisplayName', 'det(A - λI)'), hold on
plot([0 7], [0 0], 'Color', '#8c8c8c')
plot([2 5], [0 0], 'o', 'Color', '#000000', 'DisplayName', 'roots')
xlabel('λ'), legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$p(\lambda) = \det(\lambda I - A)$ is a polynomial of degree $n$: its roots are the eigenvalues. For $2\times 2$

$$p(\lambda) = \lambda^2 - (a + d)\lambda + (ad - bc) \tag{1}$$

Here $\lambda^2 - 7\lambda + 10 = (\lambda - 5)(\lambda - 2)$.

## Compute

```matlab
p = real(poly(A));
fprintf('coefficients %s\n', show(p, 4))
fprintf('roots %s\n', cx(roots(p)))
for l = [5 2]
  fprintf('lambda = %d: null space of A - λI\n%s\n', l, showm(special_solutions(A - l * eye(2))))
end
```

```text
coefficients [1 -7 10]
roots [5  2]
lambda = 5: null space of A - λI
[ 1 ]
[ 1 ]
lambda = 2: null space of A - λI
[ -0.5 ]
[    1 ]
```

## Check

```matlab
check(abs(p(2) + 7) < 1e-12 && abs(p(3) - 10) < 1e-12, 'coefficients')
check(isequal(A * [1; 1], [5; 5]), '(1,1) with 5')
check(isequal(A * [-1; 2], [-2; 4]), '(-1,2) with 2')
disp('5 and 2')
```

```text
5 and 2
```

### Answer

5 with eigenvector $(1,1)$, and 2 with eigenvector $(-1,2)$.

## Limits

For large matrices nobody expands the polynomial: its roots are too sensitive. Eigenvalues are computed by iterations on the matrix (20.7).

## Exercises

1. Eigenvalues of a triangular matrix?
2. When is 0 an eigenvalue?

### Solutions

1. The diagonal entries.
2. When $\det A = 0$.

## Summary

- Solve $\det(A - \lambda I) = 0$, then find each null space.
