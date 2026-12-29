# 8.2 The change of basis matrix, and which way it goes

**Question.** Bruno uses $b_1 = (2,1)$, $b_2 = (-1,1)$. Carla uses $c_1 = (1,0)$, $c_2 = (1,1)$. Bruno calls a point $(2, 3)$. What does Carla call it?

**You need:** 8.1. **You get:** one matrix that translates from one basis to another.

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
B = [2 -1; 1 1];
C = [1 1; 0 1];
v = B * [2; 3];
blue = '#2a78d6'; orange = '#eb6834'; black = '#000000';

figure('Position', [100 100 900 460])
subplot(1, 2, 1), transformed_grid(B, 5, '#d0d0d0'), arrow(B(:, 1), blue), arrow(B(:, 2), orange), arrow(v, black), axis equal, xlim([-5 5]), ylim([-1 7]), title('Bruno''s grid')
subplot(1, 2, 2), transformed_grid(C, 7, '#d0d0d0'), arrow(C(:, 1), blue), arrow(C(:, 2), orange), arrow(v, black), axis equal, xlim([-5 5]), ylim([-1 7]), title('Carla''s grid')
```

![Figure 1](lesson.m_images/cell-003-1.png)

One arrow, two grids.

## Equations

Both describe the same arrow:

$$v = B\,[v]_B = C\,[v]_C \tag{1}$$

so

$$[v]_C = \underbrace{C^{-1}B}_{P_{C \leftarrow B}}\,[v]_B \tag{2}$$

Read $P_{C\leftarrow B}$ from right to left: it takes Bruno's numbers and gives Carla's. **Its columns are Bruno's basis arrows written in Carla's coordinates.**

## Compute

```matlab
P = inv(C) * B;
fprintf('P =\n%s\n', showm(P))
carla = P * [2; 3];
fprintf('Carla: %s\n', show(carla, 4))
```

```text
P =
[ 1  -2 ]
[ 1   1 ]
Carla: [-4 5]
```

## Check

```matlab
fprintf('Bruno''s arrow: %s, Carla''s arrow: %s\n', show(v, 2), show(C * carla, 2))
for j = 1:2
  fprintf('b%d for Carla: %s\n', j, show(C \ B(:, j), 2))
end
check(norm(carla - [-4; 5]) < 1e-12, '(-4, 5)')
check(norm(C * carla - v) < 1e-12, 'same arrow')
```

```text
Bruno's arrow: [1 5], Carla's arrow: [1 5]
b1 for Carla: [1 1]
b2 for Carla: [-2 1]
```

### Answer

Carla calls it $(-4, 5)$.

## Limits

The commonest mistake is using $P$ the wrong way round. Test on a basis arrow: $[b_1]_B = (1,0)$ must give $b_1$ in the new coordinates.

## Exercises

1. What is $P_{E \leftarrow B}$, where $E$ is the standard basis?
2. What is $P_{B\leftarrow B}$?

### Solutions

1. $B$.
2. $I$.

## Summary

- $P_{C \leftarrow B} = C^{-1}B$.
- Its columns are the old basis in new coordinates.
