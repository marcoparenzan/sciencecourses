# 2.3 Stretching and reflecting

**Question.** A mirror lies along the line $y = x/2$. Where is the image of the point $(5, 0)$?

**You need:** 2.1. **You get:** the matrices of stretches and mirrors, and what orientation is.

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
```

```matlab
fx = [0 1 1 0.4 0.4 0.8 0.8 0.4 0.4 0];
fy = [0 0 0.3 0.3 0.7 0.7 1 1 1.6 1.6];
blue = '#2a78d6'; orange = '#eb6834'; gray = '#8c8c8c'; black = '#000000';
function shape(M, color, fx, fy)
  p = M * [fx; fy];
  fill(p(1, :), p(2, :), color, 'FaceAlpha', 0.5); hold on
end

stretch = [2 0; 0 0.5];
swap = [0 1; 1 0];

figure('Position', [100 100 900 450])
subplot(1, 2, 1), shape(eye(2), gray, fx, fy), shape(stretch, blue, fx, fy), axis equal, grid on, title('stretch')
subplot(1, 2, 2), shape(eye(2), gray, fx, fy), shape(swap, orange, fx, fy), plot([-0.2 2], [-0.2 2], '--', 'Color', black, 'LineWidth', 1), axis equal, grid on, title('mirror on y = x')
```

![Figure 1](lesson.m_images/cell-003-1.png)

The grey letter is before, the coloured one after. The mirrored letter cannot be turned back into the grey one by sliding and rotating it in the plane: its **orientation** has changed.

## Equations

A stretch by $s$ along $x$ and $t$ along $y$:

$$\begin{bmatrix} s & 0 \\ 0 & t \end{bmatrix} \tag{1}$$

A mirror on the line at angle $\theta$ keeps the direction $u = (\cos\theta, \sin\theta)$ and reverses the one at right angles. Following the two basis arrows gives

$$R_\theta = \begin{bmatrix} \cos 2\theta & \sin 2\theta \\ \sin 2\theta & -\cos 2\theta \end{bmatrix} \tag{2}$$

## Compute

```matlab
theta = atan(0.5);
mirror = [cos(2*theta) sin(2*theta); sin(2*theta) -cos(2*theta)];
p = [5; 0];
image_p = mirror * p;
fprintf('%s\n', showm(mirror))
fprintf('image of (5, 0): %s\n', show(image_p, 4))

figure
plot([-2 6], [-1 3], '--', 'Color', black, 'LineWidth', 1, 'DisplayName', 'mirror'), hold on
arrow(p, gray, '(5, 0)')
arrow(image_p, blue, 'image')
plot([p(1) image_p(1)], [p(2) image_p(2)], ':', 'Color', gray, 'LineWidth', 1)
axis equal, grid on, legend('Location', 'northwest')
```

```text
[ 0.6   0.8 ]
[ 0.8  -0.6 ]
image of (5, 0): [3 4]
```

![Figure 2](lesson.m_images/cell-005-1.png)

## Check

A mirror keeps lengths, leaves its own line alone, and done twice gives the start:

```matlab
fprintf('lengths %s and %s\n', num(norm(p)), num(norm(image_p)))
fprintf('on the mirror: %s\n', show(mirror * [2; 1], 4))
fprintf('%s\n', showm(mirror * mirror))
check(abs(image_p(1) - 3) < 1e-12 && abs(image_p(2) - 4) < 1e-12, '(3, 4)')
fprintf('determinants: stretch %s, mirror %s\n', num(det(stretch), 2), num(det(mirror), 2))
```

```text
lengths 5 and 5
on the mirror: [2 1]
[ 1  0 ]
[ 0  1 ]
determinants: stretch 1, mirror -1
```

### Answer

At $(3, 4)$.

## Limits

This mirror passes through the origin. A mirror elsewhere moves the origin and needs the construction of 2.9.

## Exercises

1. Which matrix mirrors on the $x$ axis?
2. What does $\begin{bmatrix}-1&0\\0&-1\end{bmatrix}$ do? Is it a mirror?

### Solutions

1. $\begin{bmatrix}1&0\\0&-1\end{bmatrix}$, formula (2) with $\theta = 0$.
2. A half turn. It keeps orientation, so it is not a mirror.

## Summary

- A diagonal matrix stretches along the axes.
- A mirror keeps one direction and reverses the perpendicular one.
- Mirrors flip orientation; the determinant says so with a minus sign (11.2).
