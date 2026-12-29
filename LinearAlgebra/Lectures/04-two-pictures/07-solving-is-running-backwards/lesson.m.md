# 4.7 Solving is running a movement backwards

**Question.** A movement has taken some point to $(1, 5)$. Which point was it?

**You need:** 3.6, 4.2. **You get:** the third view of a system, as a preimage.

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
b = [1; 5];
x = A \ b;

figure('Position', [100 100 900 450])
subplot(1, 2, 1), transformed_grid(eye(2), 4, '#d0d0d0'), arrow(x, '#2a78d6', 'x, unknown'), axis equal, xlim([-3 6]), ylim([-1 7]), legend('Location', 'southeast'), title('before')
subplot(1, 2, 2), transformed_grid(A, 4, '#d0d0d0'), arrow(b, '#000000', 'b, seen'), axis equal, xlim([-3 6]), ylim([-1 7]), legend('Location', 'southeast'), title('after A')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$A x = b \quad\Longleftrightarrow\quad x = A^{-1}b \qquad (\det A \neq 0) \tag{1}$$

If $A$ is singular the movement has flattened the space: either nothing was sent to $b$, or a whole line or plane was.

## Compute

```matlab
fprintf('x = %s\n', show(x, 4))
fprintf('A^-1 b = %s\n', show(inv(A) * b, 4))
```

```text
x = [2 3]
A^-1 b = [2 3]
```

The points that land inside a square of side 1 around $b$ form a parallelogram:

```matlab
q = [0.5 1.5 1.5 0.5; 4.5 4.5 5.5 5.5];     % one corner in each column
p = inv(A) * q;
figure
fill(q(1, :), q(2, :), '#eb6834', 'FaceAlpha', 0.6, 'DisplayName', 'square around b'), hold on
fill(p(1, :), p(2, :), '#2a78d6', 'FaceAlpha', 0.6, 'DisplayName', 'where it came from')
arrow(x, '#2a78d6'), arrow(b, '#000000')
grid on, axis equal, xlim([-1 4]), ylim([0 6.5]), legend('Location', 'southeast')
```

![Figure 2](lesson.m_images/cell-007-1.png)

## Check

```matlab
for i = 1:4
  back = A * p(:, i);
  check(max(abs(back - q(:, i))) < 1e-12, 'corner returns')
end
disp('every corner returns to the square')
```

```text
every corner returns to the square
```

### Answer

The point $(2, 3)$.

## Limits

The size of the preimage compared with the target shows how errors in $b$ travel to $x$: here it shrinks, near singularity it grows enormously (4.8).

## Exercises

1. Which point goes to $(0, 0)$?
2. How large is the area of the parallelogram above?

### Solutions

1. The origin, since $A$ is invertible.
2. $1/\det A = 1/3$.

## Summary

- Solving $Ax = b$ asks which point was moved to $b$.
- Invertible: exactly one.
