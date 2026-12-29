# 8.6 Choosing the basis that makes a map simple

**Question.** What does $\begin{bmatrix}2&1\\1&2\end{bmatrix}$ really do to the plane?

**You need:** 8.5. **You get:** the preview of eigenvectors.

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

% The eigenvalues of a matrix that has real ones, the largest first.
function s = eigen_text(A)
  values = sort(real(eig(A)), 'descend');
  s = '[';
  for k = 1:numel(values)
    if k > 1, s = [s ', ']; end
    s = [s num(values(k)) '+0j'];
  end
  s = [s ']'];
end
```

```matlab
A = [2 1; 1 2];
t = linspace(0, 2 * pi, 200);
cx = cos(t); cy = sin(t);

figure
plot(cx, cy, 'Color', '#8c8c8c', 'LineWidth', 1.5, 'DisplayName', 'circle'), hold on
plot(2 * cx + cy, cx + 2 * cy, 'Color', '#000000', 'LineWidth', 1.5, 'DisplayName', 'its image')
h = sqrt(0.5);
arrow([h h], '#2a78d6'), arrow([3*h 3*h], '#2a78d6', '', [0 0], 1)
arrow([h -h], '#eb6834'), arrow(A * [h; -h], '#eb6834', '', [0 0], 4)
axis equal, grid on, legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

The circle becomes an ellipse. Its long axis lies along $(1,1)$, its short one along $(1,-1)$, and arrows in those two directions do not turn.

## Equations

$$A\begin{bmatrix}1\\1\end{bmatrix} = 3\begin{bmatrix}1\\1\end{bmatrix}, \qquad A\begin{bmatrix}1\\-1\end{bmatrix} = 1\begin{bmatrix}1\\-1\end{bmatrix} \tag{1}$$

Take these two arrows as the basis $B$. Then

$$B^{-1}AB = \begin{bmatrix}3&0\\0&1\end{bmatrix} \tag{2}$$

The map is a stretch by 3 along one diagonal, and nothing along the other.

## Compute

```matlab
B = [1 1; 1 -1];
D = inv(B) * (A * B);
fprintf('%s\n', showm(D))
```

```text
[ 3  0 ]
[ 0  1 ]
```

A basis chosen at random gives no such simplicity:

```matlab
other = [1 2; 0 1];
fprintf('%s\n', showm(inv(other) * (A * other)))
```

```text
[ 0  -3 ]
[ 1   4 ]
```

## Check

```matlab
check(max(max(abs(D - diag([3 1])))) < 1e-12, 'diag(3, 1)')
fprintf('eigenvalues: %s\n', eigen_text(A))
```

```text
eigenvalues: [3+0j, 1+0j]
```

### Answer

It stretches the direction $(1,1)$ three times and leaves $(1,-1)$ alone.

## Limits

Here we guessed the directions. Part 13 finds them for any matrix; some matrices have complex ones (13.5).

## Exercises

1. What does $A$ do to $(2, 0) = (1,1) + (1,-1)$?
2. What is $A^{10}$ in the basis $B$?

### Solutions

1. $3(1,1) + (1,-1) = (4, 2)$.
2. $\operatorname{diag}(3^{10}, 1)$.

## Summary

- Directions that do not turn make the best basis.
- In that basis the map only stretches.
