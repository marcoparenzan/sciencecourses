# 7.2 The null space: what is sent to zero

**Question.** Which vectors does the same matrix $A$ send to zero?

**You need:** 7.1. **You get:** the second subspace.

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

function arrow3(v, color, label)
  if nargin < 3, label = ''; end
  quiver3(0, 0, 0, v(1), v(2), v(3), 0, 'Color', color, 'LineWidth', 2, 'DisplayName', label);
  hold on
end

% 3-D axes: a box of half side radius, seen from this direction.
function space(radius, elevation, azimuth)
  hold on
  view(azimuth + 90, elevation);
  xlim(radius * 4 / 3 * [-1 1]); ylim(radius * 4 / 3 * [-1 1]); zlim(radius * [-1 1]);
  grid on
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
```

```matlab
A = [1 0 1; 0 1 1; 1 1 2];
N = special_solutions(A); n = N(:, 1);
figure('Position', [100 100 700 600])
space(2, 20, -65)
plot3([2*n(1) -2*n(1)], [2*n(2) -2*n(2)], [2*n(3) -2*n(3)], 'Color', '#000000', 'LineWidth', 2.5, 'DisplayName', 'sent to zero')
for p = [1 0; 0 1; 0 0]
  arrow3(p, '#2a78d6')
  plot3([p(1)+n(1) p(1)-n(1)], [p(2)+n(2) p(2)-n(2)], [p(3)+n(3) p(3)-n(3)], 'Color', '#8c8c8c', 'LineWidth', 1)
end
legend('Location', 'northwest'), title('each grey line lands on one point')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$N(A) = \{\, x : Ax = 0 \,\} \tag{1}$$

It is a subspace of $\mathbb{R}^n$, the input side. Adding one of its elements does not change the output:

$$A(x + n) = Ax \tag{2}$$

## Compute

```matlab
fprintf('null space:\n%s\n', showm(special_solutions(A)))
for t = [-1 0 2]
  x = [1; 0; 0] + t * n;
  fprintf('A %s = %s\n', show(x, 0), show(A * x, 0))
end
```

```text
null space:
[ -1 ]
[ -1 ]
[  1 ]
A [2 1 -1] = [1 0 1]
A [1 0 0] = [1 0 1]
A [-1 -2 2] = [1 0 1]
```

## Check

```matlab
check(norm(A * n) < 1e-12, 'A n = 0')
check(isequal(n, [-1; -1; 1]), '(-1, -1, 1)')
fprintf('dimensions: %d + %d = 3\n', rank(A), size(special_solutions(A), 2))
```

```text
dimensions: 2 + 1 = 3
```

### Answer

The multiples of $(-1,-1,1)$: a line.

## Limits

$N(A)$ lives where $x$ lives, $C(A)$ where $b$ lives. For a non-square matrix these are spaces of different sizes.

## Exercises

1. What is $N(A)$ for an invertible $A$?
2. Is $\{x : Ax = b\}$, with $b \ne 0$, a subspace?

### Solutions

1. $\{0\}$.
2. No: it does not contain 0.

## Summary

- $N(A)$: the directions that $A$ flattens.
- Solutions of $Ax = b$ come in families that differ by elements of $N(A)$.
