# 3.9 Block multiplication

**Question.** Two rigid movements of the plane, each a rotation $R$ and a shift $t$. What are the rotation and the shift of the two in a row?

**You need:** 2.9, 3.2. **You get:** multiplication of matrices made of blocks.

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
function M = rigid(deg, tx, ty), M = [cosd(deg) -sind(deg) tx; sind(deg) cosd(deg) ty; 0 0 1]; end
first = rigid(30, 3, 0); second = rigid(60, 0, 2);
both = second * first;
flag_points = [0 0 1; 0 1.2 1; 0.8 0.9 1; 0 0.6 1];

function draw_flag(M, color, name, points)
  p = points * M';
  plot(p(:, 1), p(:, 2), 'Color', color, 'LineWidth', 2, 'DisplayName', name); hold on
end

figure
draw_flag(eye(3), '#8c8c8c', 'start', flag_points)
draw_flag(first, '#2a78d6', 'after the first', flag_points)
draw_flag(both, '#eb6834', 'after both', flag_points)
axis equal, grid on, legend('Location', 'northwest'), xlim([-3 5]), ylim([-0.5 7])
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

Matrices cut into blocks of fitting sizes multiply block by block, keeping the order inside each product:

$$\begin{bmatrix}R_2 & t_2\\0 & 1\end{bmatrix}\begin{bmatrix}R_1 & t_1\\0 & 1\end{bmatrix} = \begin{bmatrix}R_2R_1 & R_2t_1 + t_2\\0&1\end{bmatrix} \tag{1}$$

The rotations compose; the first shift is turned by the second rotation before the second shift is added.

## Compute

```matlab
R = second(1:2, 1:2) * first(1:2, 1:2);
t = second(1:2, 1:2) * first(1:2, 3) + second(1:2, 3);
fprintf('R2 R1 =\n%s\n', showm(R))
fprintf('R2 t1 + t2 = %s\n', show(t, 4))
fprintf('full product:\n%s\n', showm(both))
```

```text
R2 R1 =
[ 0  -1 ]
[ 1   0 ]
R2 t1 + t2 = [1.5 4.5981]
full product:
[ 0  -1     1.5 ]
[ 1   0  4.5981 ]
[ 0   0       1 ]
```

## Check

```matlab
difference = both(1:2, 1:2) - R;
check(max(abs(difference(:))) < 1e-12, 'rotation block')
check(norm(both(1:2, 3) - t) < 1e-12, 'shift block')
disp('blocks agree')
```

```text
blocks agree
```

### Answer

The rotation is $R_2R_1$ (here $90°$), the shift $R_2t_1 + t_2$.

## Limits

Block sizes must match where they meet, and blocks do not commute even when they are square.

## Exercises

1. What is the square of $\begin{bmatrix}I & B\\0 & I\end{bmatrix}$?
2. What is its inverse?

### Solutions

1. $\begin{bmatrix}I & 2B\\0&I\end{bmatrix}$.
2. $\begin{bmatrix}I & -B\\0&I\end{bmatrix}$.

## Summary

- Blocks multiply like numbers, in order.
- Large structured problems are solved by blocks; computers also use blocks for speed.
