# 8.10 Frames in 3D: camera, robot, aircraft

**Question.** A camera stands at $(1, 2, 0)$, turned by $90°$ about the vertical. Where, as the camera sees it, is an object at $(1, 5, 1)$?

**You need:** 2.8, 2.9, 8.9. **You get:** how to change frame: a new origin and a new basis.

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

function arrow3(v, color, label)
  if nargin < 3, label = ''; end
  quiver3(0, 0, 0, v(1), v(2), v(3), 0, 'Color', color, 'LineWidth', 2, 'DisplayName', label);
  hold on
end

% 3-D axes: a box of half side radius, seen from this direction.
function space(radius, elevation, azimuth)
  hold on
  view(azimuth + 90, elevation);
  xlim(radius * 4 / 3 * [-1 1]); ylim(radius * 4 / 3 * [-1 1]); zlim(radius * [-1 1]);
  grid on
end
```

```matlab
R = [0 -1 0; 1 0 0; 0 0 1];
centre = [1; 2; 0]; p = [1; 5; 1];

figure('Position', [100 100 700 600])
space(4, 30, -25)
arrow3([1.5 0 0], '#8c8c8c'), arrow3([0 1.5 0], '#8c8c8c'), arrow3([0 0 1.5], '#8c8c8c')
colours = {'#2a78d6', '#eb6834', '#1b9e5a'}; names = {'camera x', 'camera y', 'camera z'};
for j = 1:3
  a = 1.5 * R(:, j);
  quiver3(centre(1), centre(2), centre(3), a(1), a(2), a(3), 0, 'Color', colours{j}, 'LineWidth', 2, 'DisplayName', names{j})
end
plot3(p(1), p(2), p(3), 'o', 'Color', '#000000', 'MarkerSize', 8), text(p(1), p(2), p(3), 'object')
legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

The columns of $R$ are the camera's axes written in the world, $c$ its position. A point with camera coordinates $q$ is at

$$p = R\,q + c \tag{1}$$

so

$$q = R^\mathsf{T}(p - c) \tag{2}$$

First move the origin, then change the basis. With homogeneous coordinates (2.9) both fit one 4×4 matrix.

## Compute

```matlab
q = R' * (p - centre);
fprintf('seen by the camera: %s\n', show(q, 2))

pose = [0 -1 0 1; 1 0 0 2; 0 0 1 0; 0 0 0 1];
h = pose \ [1; 5; 1; 1];
fprintf('with the 4 by 4 matrix: %s\n', show(h, 2))
```

```text
seen by the camera: [3 0 1]
with the 4 by 4 matrix: [3 0 1 1]
```

## Check

```matlab
back = R * q + centre;
fprintf('back in the world: %s\n', show(back, 2))
check(isequal(back, p), 'the same point')
check(norm(q - [3; 0; 1]) < 1e-12, '(3, 0, 1)')
```

```text
back in the world: [1 5 1]
```

### Answer

At $(3, 0, 1)$ in the camera's frame: 3 along its $x$ axis, 1 up.

## Limits

Cameras name their axes in different ways (some look along $z$, some along $-z$). The formulas are the same; the meaning of the columns must be agreed.

## Exercises

1. Where does the camera see its own position?
2. What is the inverse of the pose $(R, c)$?

### Solutions

1. $(0,0,0)$.
2. The pose $(R^\mathsf{T}, -R^\mathsf{T}c)$.

## Summary

- A frame is an origin and a basis.
- World to frame: subtract the origin, multiply by $R^\mathsf{T}$.
