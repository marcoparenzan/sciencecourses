# 3.3 Four readings of the same product

**Question.** Can $\begin{bmatrix}1&2\\3&4\end{bmatrix}\begin{bmatrix}5&6\\7&8\end{bmatrix}$ be computed in ways that teach something each?

**You need:** 3.2. **You get:** four views of $AB$; later lessons pick the one that makes them easy.

## The picture

The fourth reading splits the product into two flat maps, each squeezing the plane onto a line:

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
```

```matlab
A = [1 2; 3 4];
B = [5 6; 7 8];
first = A(:, 1) * B(1, :);
second = A(:, 2) * B(2, :);
blue = '#2a78d6'; orange = '#eb6834'; gray = '#8c8c8c';

figure('Position', [100 100 900 450])
subplot(1, 2, 1), arrow(first(:, 2), orange), arrow(first(:, 1), blue, '', [0 0], 5), plot([0 8], [0 24], '--', 'Color', gray, 'LineWidth', 0.8), grid on, title('column 1 of A, row 1 of B')
subplot(1, 2, 2), arrow(second(:, 2), orange), arrow(second(:, 1), blue, '', [0 0], 5), plot([0 18], [0 36], '--', 'Color', gray, 'LineWidth', 0.8), grid on, title('column 2 of A, row 2 of B')
```

![Figure 1](lesson.m_images/cell-003-1.png)

In each panel the two columns lie on one line: that is what a matrix of rank one looks like (7.8).

## Equations

With columns $a_k$ of $A$ and rows $\beta_k^\mathsf{T}$ of $B$:

| Reading | Formula |
|---|---|
| entries | $(AB)_{ij} = $ row $i$ of $A$ · column $j$ of $B$ |
| columns | column $j$ of $AB$ = $A\,b_j$ |
| rows | row $i$ of $AB$ = (row $i$ of $A$) $B$ |
| pieces | $AB = \sum_k a_k \beta_k^\mathsf{T}$ |

A column times a row, $a\,\beta^\mathsf{T}$, is a whole matrix: the **outer product**.

## Compute

```matlab
entries = zeros(2);
for i = 1:2
  for j = 1:2, entries(i, j) = dot(A(i, :), B(:, j)'); end
end
columns = [A * B(:, 1), A * B(:, 2)];
rows = [(B' * A(1, :)')'; (B' * A(2, :)')'];
pieces = first + second;
fprintf('first piece:\n%s\nsecond piece:\n%s\n', showm(first), showm(second))
fprintf('sum:\n%s\n', showm(pieces))
```

```text
first piece:
[  5   6 ]
[ 15  18 ]
second piece:
[ 14  16 ]
[ 28  32 ]
sum:
[ 19  22 ]
[ 43  50 ]
```

## Check

```matlab
expected = [19 22; 43 50];
check(isequal(entries, expected), '19 22 43 50')
check(isequal(columns, expected), '19 22 43 50')
check(isequal(rows, expected), '19 22 43 50')
check(isequal(pieces, expected), '19 22 43 50')
disp('all four readings agree')
```

```text
all four readings agree
```

### Answer

Yes: by entries, by columns, by rows and as a sum of rank-one pieces, always $\begin{bmatrix}19&22\\43&50\end{bmatrix}$.

## Limits

The four readings are the same multiplications in a different order. In floating point a different order can change the last digits.

## Exercises

1. How many rank-one pieces does a product of a $5\times3$ and a $3 \times 4$ have?
2. Write $\begin{bmatrix}1\\2\end{bmatrix}\begin{bmatrix}3&4\end{bmatrix}$.

### Solutions

1. Three.
2. $\begin{bmatrix}3&4\\6&8\end{bmatrix}$.

## Summary

- Entries to compute by hand; columns to see movements.
- Rows to see elimination (5.2).
- Pieces to see the SVD (17.3).
