# 5.2 Each step is a matrix

**Question.** Is there one matrix that performs all the elimination of $A = \begin{bmatrix}1&2&1\\3&8&1\\0&4&1\end{bmatrix}$?

**You need:** 3.3, 5.1. **You get:** row operations as multiplications on the left.

## The picture

Each step is a shear (2.5) of the space where the columns live:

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
```

```matlab
A = [1 2 1; 3 8 1; 0 4 1];
E21 = [1 0 0; -3 1 0; 0 0 1];

figure('Position', [100 100 1200 500])
matrices = {A, E21 * A}; names = {'columns of A', 'after the first step'};
for k = 1:2
  M = matrices{k};
  subplot(1, 2, k), space(6.5, 25, -20)
  quiver3(0, 0, 0, M(1, 1), M(2, 1), M(3, 1), 0, 'Color', '#2a78d6', 'LineWidth', 4)
  arrow3(M(:, 2), '#eb6834'), arrow3(M(:, 3), '#1b9e5a')
  title(names{k})
end
```

![Figure 1](lesson.m_images/cell-003-1.png)

After the step the blue column has lost its second component.

## Equations

"Subtract 3 times row 1 from row 2" is the matrix $E_{21}$: the identity with $-3$ in row 2, column 1. Then "subtract 2 times row 2 from row 3" is $E_{32}$:

$$E_{32}E_{21}A = U \tag{1}$$

where $U$ is **upper triangular**. The single matrix is $E = E_{32}E_{21}$.

## Compute

```matlab
E32 = [1 0 0; 0 1 0; 0 -2 1];
E = E32 * E21;
U = E * A;
fprintf('E =\n%s\n', showm(E))
fprintf('U =\n%s\n', showm(U))
```

```text
E =
[  1   0  0 ]
[ -3   1  0 ]
[  6  -2  1 ]
U =
[ 1  2   1 ]
[ 0  2  -2 ]
[ 0  0   5 ]
```

## Check

```matlab
check(isequal(U, [1 2 1; 0 2 -2; 0 0 5]), 'U')
check(isequal(E, [1 0 0; -3 1 0; 6 -2 1]), 'E')
fprintf('rank before and after: %d %d\n', rank(A), rank(U))
```

```text
rank before and after: 3 3
```

### Answer

Yes: $E = \begin{bmatrix}1&0&0\\-3&1&0\\6&-2&1\end{bmatrix}$.

## Limits

The 6 in the corner of $E$ is no multiplier of any step: the steps interfere. Their inverses, in the opposite order, do not (5.6).

## Exercises

1. What matrix undoes $E_{21}$?
2. Do row operations act on the left or on the right?

### Solutions

1. The same with $+3$.
2. On the left. Multiplying on the right combines columns.

## Summary

- A row operation is a multiplication on the left.
- All of elimination is one matrix $E$, with $EA = U$.
