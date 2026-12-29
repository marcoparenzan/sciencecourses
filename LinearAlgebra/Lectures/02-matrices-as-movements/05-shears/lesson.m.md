# 2.5 Shears

**Question.** To make an italic letter, a program slides each point to the right by a quarter of its height. Where does the point $(0, 4)$ go, and does the letter get bigger?

**You need:** 2.1. **You get:** the movement that slides layers, the heart of elimination (5.2).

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
hx = [0 0.6 0.6 2 2 2.6 2.6 2 2 0.6 0.6 0];
hy = [0 0 1.7 1.7 0 0 4 4 2.3 2.3 4 4];
S = [1 0.25; 0 1];
moved = S * [hx; hy];
sx = moved(1, :); sy = moved(2, :);
blue = '#2a78d6'; gray = '#8c8c8c'; black = '#000000';

figure
fill(hx, hy, gray, 'FaceAlpha', 0.4, 'DisplayName', 'upright'), hold on
fill(sx, sy, blue, 'FaceAlpha', 0.5, 'DisplayName', 'italic')
arrow([1 0], black, '', [0 4])
axis equal, grid on, xlim([-1 5]), ylim([-0.5 4.8]), legend('Location', 'southeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

The bottom stays; the higher a point, the further it slides. Think of a deck of cards pushed sideways.

## Equations

$$S = \begin{bmatrix} 1 & k \\ 0 & 1 \end{bmatrix}, \qquad S\begin{bmatrix}x\\y\end{bmatrix} = \begin{bmatrix} x + k y \\ y \end{bmatrix} \tag{1}$$

Every horizontal layer moves as a whole, so **areas do not change**. The shear is undone by the opposite one:

$$\begin{bmatrix} 1 & k \\ 0 & 1 \end{bmatrix}^{-1} = \begin{bmatrix} 1 & -k \\ 0 & 1 \end{bmatrix} \tag{2}$$

## Compute

```matlab
fprintf('(0, 4) goes to %s\n', show(S * [0; 4], 2))

function s = area_of(x, y)
  s = 0;
  for i = 1:numel(x)
    k = mod(i, numel(x)) + 1;
    s = s + x(i) * y(k) - x(k) * y(i);
  end
  s = s / 2;
end
fprintf('area before %s, after %s\n', num(area_of(hx, hy)), num(area_of(sx, sy)))
```

```text
(0, 4) goes to [1 4]
area before 5.64, after 5.64
```

## Check

```matlab
back = [1 -0.25; 0 1];
fprintf('%s\n', showm(back * S))
fprintf('det = %s\n', num(det(S)))
check(abs(area_of(hx, hy) - area_of(sx, sy)) < 1e-12, 'areas agree')
```

```text
[ 1  0 ]
[ 0  1 ]
det = 1
```

### Answer

To $(1, 4)$. The letter leans but its area is the same.

## Limits

A shear keeps area but not lengths or angles: the upright strokes of the letter become longer than before.

## Exercises

1. Write the shear that slides upwards by twice the distance from the $y$ axis.
2. Where does $(1, 1)$ go under it?

### Solutions

1. $\begin{bmatrix}1&0\\2&1\end{bmatrix}$.
2. $(1, 3)$.

## Summary

- A shear slides parallel layers in proportion to their distance from a fixed line.
- Area and orientation are kept.
- Its inverse slides back.
