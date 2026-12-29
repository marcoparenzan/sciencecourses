# 8.1 The same arrow, other numbers

**Question.** Anna describes positions with steps to the right and up. Bruno uses steps along $b_1 = (2, 1)$ and $b_2 = (-1, 1)$. Anna calls a point $(1, 5)$. What does Bruno call it?

**You need:** the columns of a matrix (2.1), the column picture (4.2). **You get:** the difference between an arrow and its coordinates.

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
b1 = [2; 1]; b2 = [-1; 1]; v = [1; 5];
B = [b1 b2];
blue = '#2a78d6'; orange = '#eb6834'; black = '#000000';

figure('Position', [100 100 900 460])
subplot(1, 2, 1)
transformed_grid(eye(2), 6, '#d0d0d0')
arrow([1 0], blue), arrow([0 1], orange), arrow(v, black)
axis equal, xlim([-3 5]), ylim([-1 7]), title('Anna''s grid')

subplot(1, 2, 2)
transformed_grid(B, 5, '#d0d0d0')
arrow(b1, blue), arrow(b2, orange), arrow(v, black)
axis equal, xlim([-3 5]), ylim([-1 7]), title('Bruno''s grid')
```

![Figure 1](lesson.m_images/cell-003-1.png)

The black arrow is the same in the two panels. Only the grid under it is different, and the numbers that we read are the grid's.

| Symbol | Meaning |
|---|---|
| $v$ | the arrow |
| $b_1, b_2$ | a basis: two arrows not on one line |
| $B$ | the matrix whose columns are $b_1, b_2$ |
| $[v]_B$ | the coordinates of $v$ in the basis $B$ |

## Equations

The coordinates of $v$ in the basis $B$ are the two numbers $c_1, c_2$ with

$$v = c_1 b_1 + c_2 b_2 \tag{1}$$

In matrix form, with $[v]_B = (c_1, c_2)$:

$$v = B\,[v]_B \tag{2}$$

So $B$ translates **from Bruno's numbers to Anna's**. The other way needs the inverse:

$$[v]_B = B^{-1} v \tag{3}$$

In practice we do not build $B^{-1}$: we solve the system (2).

## Compute

```matlab
c = B \ v;
fprintf('B =\n%s\n', showm(B))
fprintf('Bruno''s coordinates: %s\n', show(c, 4))
fprintf('B^-1 =\n%s\n', showm(inv(B)))
```

```text
B =
[ 2  -1 ]
[ 1   1 ]
Bruno's coordinates: [2 3]
B^-1 =
[  0.3333  0.3333 ]
[ -0.3333  0.6667 ]
```

Bruno walks 2 steps of $b_1$ and 3 of $b_2$:

```matlab
figure
transformed_grid(B, 5, '#d0d0d0')
arrow(c(1) * b1, '#2a78d6', '2 b1')
arrow(c(2) * b2, '#eb6834', '3 b2', c(1) * b1)
arrow(v, '#000000', 'v')
axis equal, xlim([-3 6]), ylim([-1 7]), legend('Location', 'northwest')
```

![Figure 2](lesson.m_images/cell-007-1.png)

## Check

Translate forward and back, for this arrow and for any other:

```matlab
fprintf('B c = %s\n', show(B * c, 4))
w = [-4; 2.5];
back = B * (B \ w);
fprintf('there and back: %s\n', show(back, 4))
check(norm(back - w) < 1e-12, 'B (B^-1 w) = w')
```

```text
B c = [1 5]
there and back: [-4 2.5]
```

### Answer

Bruno calls the point $(2, 3)$.

## Limits

The two arrows of a basis must not lie on one line: then $B$ has no inverse, some points have no coordinates and others have many. Arrows that are nearly on one line form a basis, but coordinates in it become large and sensitive to rounding (20.2).

## Exercises

1. What does Bruno call the point that Anna calls $(2, 1)$?
2. Bruno says $(1, 1)$. Where is it for Anna?
3. Are $(1, 2)$ and $(-2, -4)$ a basis of the plane?

### Solutions

1. $(1, 0)$: it is $b_1$ itself.
2. $b_1 + b_2 = (1, 2)$.
3. No: the second is $-2$ times the first.

## Summary

- An arrow does not depend on a basis; its coordinates do.
- $B$, whose columns are the basis, turns coordinates into the arrow.
- $B^{-1}$ turns the arrow into coordinates.
- Next: the change of basis matrix between any two bases (8.2).
