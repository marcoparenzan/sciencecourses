# 3.2 Rows by columns, derived from composition

**Question.** Where does the rule "row times column" for $AB$ come from?

**You need:** 3.1. **You get:** the rule as a consequence, not as something to memorise.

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
```

```matlab
A = [2 -1; 1 1];
B = [1 2; 0 1];
b1 = B(:, 1); b2 = B(:, 2);
blue = '#2a78d6'; orange = '#eb6834';

figure('Position', [100 100 900 450])
subplot(1, 2, 1), transformed_grid(B, 2), arrow(b1, blue), arrow(b2, orange), axis equal, xlim([-6 6]), ylim([-6 6]), title('columns of B')
subplot(1, 2, 2), transformed_grid(A * B, 2), arrow(A * b1, blue), arrow(A * b2, orange), axis equal, xlim([-6 6]), ylim([-6 6]), title('columns of AB')
```

![Figure 1](lesson.m_images/cell-003-1.png)

The first movement $B$ puts the basis arrows on $b_1, b_2$. The second movement $A$ carries those two arrows on.

## Equations

Column $j$ of $AB$ is where $e_j$ ends: $B$ sends it to column $b_j$, then $A$ moves that.

$$AB = \begin{bmatrix} A b_1 & A b_2 & \cdots \end{bmatrix} \tag{1}$$

By 2.1, $A b_j$ is the combination of the columns of $A$ with the entries of $b_j$ as weights. Reading component $i$:

$$(AB)_{ij} = \sum_k A_{ik} B_{kj} \tag{2}$$

That is row $i$ of $A$ times column $j$ of $B$.

## Compute

```matlab
fprintf('A b1 = %s, A b2 = %s\n', show(A * b1), show(A * b2))
by_columns = [A * b1, A * b2];
by_rule = zeros(2);
for i = 1:2
  for j = 1:2
    for k = 1:2, by_rule(i, j) = by_rule(i, j) + A(i, k) * B(k, j); end
  end
end
fprintf('%s\n', showm(by_columns))
fprintf('%s\n', showm(by_rule))
```

```text
A b1 = [2.0000 1.0000], A b2 = [3.0000 3.0000]
[ 2  3 ]
[ 1  3 ]
[ 2  3 ]
[ 1  3 ]
```

## Check

```matlab
check(isequal(by_columns, by_rule), 'the two agree')
check(isequal(by_rule, A * B), 'and with the library')
disp('equal')
```

```text
equal
```

### Answer

From asking where the basis arrows end after two movements. Here $AB = \begin{bmatrix}2&3\\1&3\end{bmatrix}$.

## Limits

The product of two $n\times n$ matrices computed by (2) takes $n^3$ multiplications. Faster algorithms exist; real libraries gain more from reading memory in blocks (3.9).

## Exercises

1. Compute $\begin{bmatrix}1&2\\0&1\end{bmatrix}\begin{bmatrix}1&0\\3&1\end{bmatrix}$.
2. What size is a $2\times3$ times a $3 \times 4$?

### Solutions

1. $\begin{bmatrix}7&2\\3&1\end{bmatrix}$.
2. $2 \times 4$.

## Summary

- Column $j$ of $AB$ is $A$ applied to column $j$ of $B$.
- The row-by-column rule follows from that.
