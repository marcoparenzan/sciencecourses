# 21.1 Incidence matrices

**Question.** Which matrix describes a network of 4 points and 5 wires?

**You need:** 7.6. **You get:** graphs as matrices.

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
at = [0 0; 1 1; 2 0; 1 -1];
edges = [1 2; 2 3; 1 3; 1 4; 4 3];
figure('Position', [100 100 700 500])
for e = 1:5
  a = edges(e, 1); b = edges(e, 2);
  plot([at(a, 1) at(b, 1)], [at(a, 2) at(b, 2)], 'Color', '#8c8c8c', 'LineWidth', 2), hold on
  text((at(a, 1) + at(b, 1)) / 2, (at(a, 2) + at(b, 2)) / 2 + 0.08, sprintf('e%d', e))
end
for i = 1:4
  plot(at(i, 1), at(i, 2), 'o', 'Color', '#2a78d6', 'MarkerSize', 12)
  text(at(i, 1) + 0.07, at(i, 2) + 0.07, sprintf('%d', i))
end
axis equal, xlim([-0.4 2.4]), ylim([-1.4 1.4])
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

One row for each edge, $-1$ at its start and $+1$ at its end. Then $(Ax)_e$ is the **difference** of $x$ along edge $e$.

$$N(A) = \text{constants}, \qquad \operatorname{rank}A = n - 1, \qquad \dim N(A^\mathsf{T}) = m - n + 1 \tag{1}$$

for a connected graph: the last are the independent **loops**.

## Compute

```matlab
A = zeros(5, 4);
for e = 1:5, A(e, edges(e, 1)) = -1; A(e, edges(e, 2)) = 1; end
r = rank(A);
fprintf('A =\n%s\n', showm(A))
fprintf('rank %d, loops %d\n', r, 5 - r)
fprintf('loops:\n%s\n', showm(special_solutions(A')))
```

```text
A =
[ -1   1  0   0 ]
[  0  -1  1   0 ]
[ -1   0  1   0 ]
[ -1   0  0   1 ]
[  0   0  1  -1 ]
rank 3, loops 2
loops:
[ -1  -1 ]
[ -1  -1 ]
[  1   0 ]
[  0   1 ]
[  0   1 ]
```

## Check

```matlab
check(r == 3 && size(special_solutions(A'), 2) == 2, '3 and 2')
check(all(A * ones(4, 1) == 0), 'constants have no differences')
disp('two independent loops')
```

```text
two independent loops
```

### Answer

The $5\times4$ incidence matrix, of rank 3.

## Limits

The orientation of an edge is a convention: flipping it changes a sign, not the subspaces.

## Exercises

1. Loops in a tree?
2. Rank for two separate pieces with $n$ points in all?

### Solutions

1. None.
2. $n - 2$.

## Summary

- Differences, loops and connectedness are the four subspaces.
