# 6.5 Basis

**Question.** Is $\{(1,1), (1,-1)\}$ a basis of the plane? Is it still one with $(1,0)$ added?

**You need:** 6.3, 6.4. **You get:** sets that are just large enough.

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

% An arrow in the plane from start to start + v.
function arrow(v, color, label, start, width)
  if nargin < 3, label = ''; end
  if nargin < 4, start = [0 0]; end
  if nargin < 5, width = 2; end
  quiver(start(1), start(2), v(1), v(2), 0, 'Color', color, 'LineWidth', width, 'DisplayName', label);
  hold on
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
B = [1 1; 1 -1];
figure
transformed_grid(B, 4, '#d0d0d0')
arrow(B(:, 1), '#2a78d6', 'b1'), arrow(B(:, 2), '#eb6834', 'b2')
arrow([1 0], '#8c8c8c', '(1, 0), redundant')
axis equal, xlim([-3 3]), ylim([-3 3]), legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

A **basis** is a set that is independent **and** spans the space. Then every vector has one and only one set of coordinates: two different sets would subtract to a non-trivial combination giving zero.

| | spans | independent |
|---|---|---|
| too few | no | maybe |
| basis | yes | yes |
| too many | maybe | no |

## Compute

```matlab
third = B \ [1; 0];
fprintf('rank of the pair: %d\n', rank(B))
fprintf('(1, 0) = %s in b1, b2\n', show(third))
three = [1 1 1; 1 -1 0];
fprintf('free combinations of the three:\n%s\n', showm(special_solutions(three)))
```

```text
rank of the pair: 2
(1, 0) = [0.5000 0.5000] in b1, b2
free combinations of the three:
[ -0.5 ]
[ -0.5 ]
[    1 ]
```

## Check

With the redundant arrow, coordinates are no longer unique:

```matlab
N = special_solutions(three);
first = [0.5; 0.5; 0];
second = first + N(:, 1);
fprintf('%s and %s give %s and %s\n', show(first), show(second), show(three * first), show(three * second))
check(rank(B) == 2 && norm(three * first - three * second) < 1e-12, 'two sets of weights')
```

```text
[0.5000 0.5000 0.0000] and [0.0000 0.0000 1.0000] give [1.0000 0.0000] and [1.0000 0.0000]
```

### Answer

The pair is a basis. With $(1,0)$ added it still spans but is no longer independent: not a basis.

## Limits

A space has infinitely many bases. Choosing a good one is half of linear algebra (part 8).

## Exercises

1. Give a basis of the line $y = 3x$.
2. And of the plane $x + y + z = 0$.

### Solutions

1. $\{(1,3)\}$.
2. $\{(-1,1,0), (-1,0,1)\}$.

## Summary

- Basis: independent and spanning.
- Coordinates in a basis are unique.
