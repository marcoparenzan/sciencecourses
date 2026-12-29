# 8.9 Active and passive: moving the arrow or moving the axes

**Question.** "Rotate by $30°$." The arrow $(2, 0)$ becomes $(1.732, 1)$ in one program and $(1.732, -1)$ in another. Who is wrong?

**You need:** 2.4, 8.1. **You get:** the two meanings of one rotation matrix.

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
R = [cos(pi/6) -sin(pi/6); sin(pi/6) cos(pi/6)];
v = [2; 0];
active = R * v;
passive = R \ v;

figure('Position', [100 100 900 450])
subplot(1, 2, 1), transformed_grid(eye(2), 2, '#d0d0d0'), arrow(v, '#8c8c8c'), arrow(active, '#000000'), axis equal, xlim([-3 3]), ylim([-3 3]), title('the arrow turns')
subplot(1, 2, 2), transformed_grid(R, 2, '#d0d0d0'), arrow(R(:, 1), '#2a78d6'), arrow(R(:, 2), '#eb6834'), arrow(v, '#000000'), axis equal, xlim([-3 3]), ylim([-3 3]), title('the axes turn')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

**Active:** the arrow moves, the axes stay.

$$v' = R v \tag{1}$$

**Passive:** the arrow stays, the axes turn by $R$; the new coordinates are

$$[v]_R = R^{-1}v = R^\mathsf{T} v \tag{2}$$

Turning the axes one way looks, from the axes, like turning the arrow the other way.

## Compute

```matlab
fprintf('active:  %s\n', show(active, 3))
fprintf('passive: %s\n', show(passive, 3))
```

```text
active:  [1.732 1]
passive: [1.732 -1]
```

## Check

In the passive case the arrow itself is unchanged:

```matlab
fprintf('R times the new numbers: %s\n', show(R * passive, 3))
check(norm(R * passive - v) < 1e-12, 'same arrow')
check(abs(active(2) - 1) < 1e-12 && abs(passive(2) + 1) < 1e-12, 'opposite angles')
```

```text
R times the new numbers: [2 0]
```

### Answer

Neither: one turns the arrow, the other the axes. Always say which.

## Limits

The same ambiguity exists for every change of basis; it returns in quantum mechanics as the two "pictures" of time evolution (24.3).

## Exercises

1. The axes turn by $90°$. What are the new coordinates of $(1, 0)$?
2. When do active and passive agree?

### Solutions

1. $(0, -1)$.
2. When $R = R^{-1}$, for example a mirror or a half turn.

## Summary

- Active: $Rv$. Passive: $R^{-1}v$.
- One matrix, two stories.
