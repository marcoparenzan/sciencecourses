# 5.5 Gauss-Jordan and the inverse

**Question.** How do we compute the inverse of $\begin{bmatrix}2&-1&0\\-1&2&-1\\0&-1&2\end{bmatrix}$?

**You need:** 3.6, 5.3. **You get:** elimination that goes on until the identity appears.

## The picture

The columns of the inverse are the arrows that $A$ sends to the basis arrows:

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
A = [2 -1 0; -1 2 -1; 0 -1 2];
Ai = inv(A);

figure('Position', [100 100 700 600])
space(1.2, 25, -55)
colours = {'#2a78d6', '#eb6834', '#1b9e5a'};
I = eye(3);
for j = 1:3
  arrow3(Ai(:, j), colours{j}, sprintf('goes to e%d', j))
  quiver3(0, 0, 0, I(1, j), I(2, j), I(3, j), 0, 'Color', '#8c8c8c', 'LineWidth', 1)
end
legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$AX = I$ is three systems with the same matrix, one for each column. Solve them together: eliminate on $[A \mid I]$ below **and above** the pivots, and divide by them:

$$[\,A \mid I\,] \;\longrightarrow\; [\,I \mid A^{-1}\,] \tag{1}$$

## Compute

```matlab
augmented = [A eye(3)];
R = rref(augmented);
fprintf('%s\n', showm(R, 2))
right = R(:, 4:6);
```

```text
[ 1  0  0  0.75  0.5  0.25 ]
[ 0  1  0   0.5    1   0.5 ]
[ 0  0  1  0.25  0.5  0.75 ]
```

## Check

```matlab
fprintf('4 A^-1 =\n%s\n', showm(4 * right))
product = A * right;
check(max(max(abs(product - eye(3)))) < 1e-12, 'A X = I')
check(abs(right(1, 1) - 0.75) < 1e-12 && abs(right(2, 2) - 1) < 1e-12, 'the entries of the answer')
```

```text
4 A^-1 =
[ 3  2  1 ]
[ 2  4  2 ]
[ 1  2  3 ]
```

### Answer

$A^{-1} = \tfrac14\begin{bmatrix}3&2&1\\2&4&2\\1&2&3\end{bmatrix}$.

## Limits

The inverse costs about three times one solve and is usually less accurate. Compute it when the inverse itself is wanted, not to solve.

## Exercises

1. What happens with a singular matrix?
2. Invert $\begin{bmatrix}2&1\\5&3\end{bmatrix}$.

### Solutions

1. The left half never becomes $I$: a row of zeros appears.
2. $\begin{bmatrix}3&-1\\-5&2\end{bmatrix}$.

## Summary

- Gauss-Jordan reduces $[A \mid I]$ to $[I \mid A^{-1}]$.
- Column $j$ of the inverse solves $Ax = e_j$.
