# 17.5 Best approximation of low rank

**Question.** Which rank-1 matrix is closest to $\begin{bmatrix}3&0\\4&5\end{bmatrix}$?

**You need:** 17.3. **You get:** the Eckart-Young theorem.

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
A = [3 0; 4 5];
[U, S, V] = svd_signed(A);
A1 = S(1) * U(:, 1) * V(:, 1)';
t = linspace(0, 2 * pi, 200);
figure('Position', [100 100 600 600])
image_of = A * [cos(t); sin(t)];
plot(image_of(1, :), image_of(2, :), 'Color', '#000000', 'LineWidth', 2, 'DisplayName', 'A: an ellipse'), hold on
image_of = A1 * [cos(t); sin(t)];
plot(image_of(1, :), image_of(2, :), 'Color', '#2a78d6', 'LineWidth', 2, 'DisplayName', 'A1: a segment')
axis equal, grid on, legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

Keep the $k$ largest terms, $A_k = \sum_{i\le k}\sigma_i u_i v_i^\mathsf{T}$. No matrix of rank $k$ is closer:

$$\|A - A_k\|_2 = \sigma_{k+1}, \qquad \|A - A_k\|_F = \sqrt{\sigma_{k+1}^2 + \cdots} \tag{1}$$

## Compute

```matlab
E = A - A1;
frobenius = @(M) sqrt(sum(sum(M .* M)));
fprintf('A1 =\n%s\n', showm(A1))
fprintf('error %s\n', num(frobenius(E)))
```

```text
A1 =
[ 1.5  1.5 ]
[ 4.5  4.5 ]
error 2.2361
```

## Check

```matlab
check(max(max(abs(A1 - [1.5 1.5; 4.5 4.5]))) < 1e-9, 'A1')
check(abs(frobenius(E) - sqrt(5)) < 1e-9, 'error is sigma 2')
rng(5)
for i = 1:2000
  check(frobenius(A - (4 * randn(2, 1)) * randn(2, 1)') >= frobenius(E) - 1e-9, 'no random rank-1 does better')
end
disp('best rank 1')
```

```text
best rank 1
```

### Answer

$\begin{bmatrix}1.5&1.5\\4.5&4.5\end{bmatrix}$, at distance $\sqrt5$.

## Limits

"Closest" refers to these norms. If $\sigma_k = \sigma_{k+1}$ the best $A_k$ is not unique.

## Exercises

1. Best rank-0 approximation and its error?
2. Error of $A_2$ here?

### Solutions

1. 0, with error $\sqrt{\sigma_1^2+\sigma_2^2}$.
2. 0.

## Summary

- Truncating the SVD is the best compression by rank.
