# 7.7 The big picture: two spaces on each side, at right angles

**Question.** For $A = \begin{bmatrix}1&2\\2&4\end{bmatrix}$ and $x = (3,1)$: which part of $x$ does the work?

**You need:** 7.6, 1.5. **You get:** the whole action of a matrix in one picture.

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
```

```matlab
A = [1 2; 2 4];
x = [3; 1]; xr = [1; 2]; xn = [2; -1];
blue = '#2a78d6'; grey = '#8c8c8c'; black = '#000000';
figure('Position', [100 100 1100 500])
subplot(1, 2, 1)
plot([-3 3], [-6 6], 'Color', blue, 'LineWidth', 1, 'DisplayName', 'row space'), hold on
plot([-4 4], [2 -2], 'Color', grey, 'LineWidth', 1, 'DisplayName', 'null space')
arrow(x, black, 'x'), arrow(xr, blue, 'x_r'), arrow(xn, grey, 'x_n')
grid on, axis equal, xlim([-4 5]), ylim([-3 4]), legend('Location', 'northwest'), title('input')
subplot(1, 2, 2)
plot([-3 6], [-6 12], 'Color', '#eb6834', 'LineWidth', 1, 'DisplayName', 'column space'), hold on
plot([-6 6], [3 -3], 'Color', grey, 'LineWidth', 1, 'DisplayName', 'left null space')
arrow(A * x, black, 'A x = A x_r')
grid on, axis equal, xlim([-4 8]), ylim([-3 11]), legend('Location', 'northwest'), title('output')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

On each side the two subspaces are **orthogonal and fill the space**:

$$N(A) \perp C(A^\mathsf{T}), \qquad N(A^\mathsf{T}) \perp C(A) \tag{1}$$

because $Ax = 0$ says that $x$ is at right angles to every row. So every $x$ splits as $x_r + x_n$, and

$$Ax = Ax_r \tag{2}$$

Between row space and column space the map is one to one.

## Compute

```matlab
u = [1; 2];
part = dot(x, u) / dot(u, u) * u;
rest = x - part;
fprintf('x_r = %s, x_n = %s\n', show(part, 2), show(rest, 2))
fprintf('A x = %s, A x_r = %s\n', show(A * x, 0), show(A * part, 0))
```

```text
x_r = [1 2], x_n = [2 -1]
A x = [5 10], A x_r = [5 10]
```

## Check

```matlab
check(dot(part, rest) == 0, 'at right angles')
check(norm(A * rest) == 0, 'x_n is sent to zero')
check(isequal(part, xr) && isequal(A * x, [5; 10]), 'the numbers of the figure')
```

### Answer

Only $x_r = (1,2)$, the part in the row space. $x_n = (2,-1)$ is lost.

## Limits

Orthogonality is what makes the split unique and natural; with another inner product the picture tilts (9.8).

## Exercises

1. Which solution of $Ax = (5,10)$ is shortest?
2. Can a non-zero vector be in both the row space and the null space?

### Solutions

1. $x_r = (1,2)$: any other adds a perpendicular piece.
2. No: it would be at right angles to itself.

## Summary

- Input: row space ⊥ null space. Output: column space ⊥ left null space.
- $A$ carries the row space onto the column space and kills the rest.
