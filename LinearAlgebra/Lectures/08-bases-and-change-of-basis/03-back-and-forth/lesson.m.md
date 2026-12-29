# 8.3 Back and forth: B and its inverse

**Question.** Carla calls a point $(-4, 5)$. Get back Bruno's numbers without starting over.

**You need:** 3.6, 8.2. **You get:** how changes of basis invert and chain.

## The picture

| From | To | Matrix |
|---|---|---|
| Bruno | standard | $B$ |
| standard | Carla | $C^{-1}$ |
| Bruno | Carla | $C^{-1}B$ |
| Carla | Bruno | $B^{-1}C$ |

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
B = [2 -1; 1 1];
C = [1 1; 0 1];
to_carla = inv(C) * B;
to_bruno = inv(B) * C;

figure('Position', [100 100 900 450])
subplot(1, 2, 1), transformed_grid(to_carla, 3), arrow(to_carla(:, 1), '#2a78d6'), arrow(to_carla(:, 2), '#eb6834'), axis equal, xlim([-6 6]), ylim([-6 6]), title('Bruno to Carla')
subplot(1, 2, 2), transformed_grid(to_bruno, 3), arrow(to_bruno(:, 1), '#2a78d6'), arrow(to_bruno(:, 2), '#eb6834'), axis equal, xlim([-6 6]), ylim([-6 6]), title('Carla to Bruno')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$P_{B\leftarrow C} = (P_{C\leftarrow B})^{-1} \tag{1}$$
$$P_{A\leftarrow C} = P_{A\leftarrow B}\,P_{B\leftarrow C} \tag{2}$$

The inner letters of (2) cancel, which shows the right order.

## Compute

```matlab
fprintf('Bruno to Carla =\n%s\n', showm(to_carla))
fprintf('Carla to Bruno =\n%s\n', showm(to_bruno))
bruno = to_bruno * [-4; 5];
fprintf('Bruno: %s\n', show(bruno, 4))
```

```text
Bruno to Carla =
[ 1  -2 ]
[ 1   1 ]
Carla to Bruno =
[  0.3333  0.6667 ]
[ -0.3333  0.3333 ]
Bruno: [2 3]
```

## Check

```matlab
product = to_bruno * to_carla;
fprintf('%s\n', showm(product))
check(norm(bruno - [2; 3]) < 1e-12, '(2, 3)')
check(max(max(abs(product - eye(2)))) < 1e-12, 'inverses')
```

```text
[ 1  0 ]
[ 0  1 ]
```

### Answer

Bruno's numbers are $(2, 3)$ again.

## Limits

Each inversion costs digits when a basis is nearly dependent. Orthonormal bases are the safe case: their inverse is the transpose (10.2).

## Exercises

1. Write $P_{E\leftarrow C}$ and $P_{C\leftarrow E}$.
2. Is (2) true when $A = C$?

### Solutions

1. $C$ and $C^{-1}$.
2. Yes: it gives $I$.

## Summary

- The way back is the inverse.
- Translations chain like products, letters cancelling.
