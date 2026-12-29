# 5.7 PA = LU and many right-hand sides

**Question.** We must solve the same matrix with a thousand different right-hand sides. Do we eliminate a thousand times?

**You need:** 5.4, 5.6. **You get:** factor once, solve cheaply.

## The picture

Solving with the factors is two easy walks:

| Step | System | Cost |
|---|---|---|
| once | $PA = LU$ | about $n^3/3$ |
| each $b$ | $Lc = Pb$, forwards | about $n^2/2$ |
| each $b$ | $Ux = c$, backwards | about $n^2/2$ |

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
```

```matlab
sizes = 1:100;
figure
plot(sizes, sizes.^3 / 3, 'Color', '#eb6834', 'LineWidth', 2, 'DisplayName', 'factor: n^3 / 3'), hold on
plot(sizes, sizes.^2, 'Color', '#2a78d6', 'LineWidth', 2, 'DisplayName', 'solve: n^2')
grid on, xlabel('n'), ylabel('multiplications'), legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$PA = LU \quad\Rightarrow\quad Ax = b \iff LUx = Pb \tag{1}$$

## Compute

```matlab
function [order, m] = factor_lu(m)
  n = size(m, 1);
  order = 1:n;
  for k = 1:n
    [~, at] = max(abs(m(k:n, k)));
    best = k + at - 1;
    m([k best], :) = m([best k], :);
    order([k best]) = order([best k]);
    for i = k+1:n
      m(i, k) = m(i, k) / m(k, k);
      m(i, k+1:n) = m(i, k+1:n) - m(i, k) * m(k, k+1:n);
    end
  end
end

function x = substitute(order, lu_packed, b)
  n = numel(b);
  x = zeros(n, 1);
  for i = 1:n, x(i) = b(order(i)); end
  for i = 2:n
    for j = 1:i-1, x(i) = x(i) - lu_packed(i, j) * x(j); end
  end
  for i = n:-1:1
    for j = i+1:n, x(i) = x(i) - lu_packed(i, j) * x(j); end
    x(i) = x(i) / lu_packed(i, i);
  end
end

A = [0 2 1; 1 1 0; 2 0 1];
[order, packed] = factor_lu(A);
fprintf('row order: %s\nL and U packed:\n%s\n', show(order - 1, 0), showm(packed))
for b = [7 3 1; 3 2 0; 5 3 0]
  fprintf('b = %s  x = %s\n', show(b, 0), show(substitute(order, packed, b), 4))
end
```

```text
row order: [2 0 1]
L and U packed:
[   2    0   1 ]
[   0    2   1 ]
[ 0.5  0.5  -1 ]
b = [7 3 5]  x = [1 2 3]
b = [3 2 3]  x = [1 1 1]
b = [1 0 0]  x = [-0.25 0.25 0.5]
```

## Check

```matlab
rng(7)
for k = 1:100
  b = randn(3, 1);
  check(norm(A * substitute(order, packed, b) - b) < 1e-10, 'solved')
end
disp('100 right-hand sides solved with one factorisation')
```

```text
100 right-hand sides solved with one factorisation
```

### Answer

No. We factor once; each new right-hand side costs only two substitutions.

## Limits

If the matrix changes, the factors are lost, except for special updates such as a change of rank one.

## Exercises

1. For $n = 1000$, about how many times cheaper is a solve than the factorisation?
2. Why keep $L$ and $U$ in one array?

### Solutions

1. About 300 times.
2. The ones of $L$ need not be stored, so both fit in the space of $A$.

## Summary

- $PA = LU$ exists for every invertible matrix.
- Factor once, substitute many times.
