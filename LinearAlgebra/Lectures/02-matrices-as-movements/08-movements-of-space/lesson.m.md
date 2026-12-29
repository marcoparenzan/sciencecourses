# 2.8 Movements of 3D space

**Question.** A box corner is at $(1, 0, 1)$. We turn the box by $90°$ about the vertical axis. Where is the corner, and would two turns about different axes give the same result in either order?

**You need:** 2.4, 2.7. **You get:** 3×3 matrices read by columns, and rotations in space.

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
function R = rz(d), R = [cosd(d) -sind(d) 0; sind(d) cosd(d) 0; 0 0 1]; end
function R = rx(d), R = [1 0 0; 0 cosd(d) -sind(d); 0 sind(d) cosd(d)]; end

function frame(M)
  space(1.1, 22, -55)
  colors = {'#2a78d6', '#eb6834', '#1b9e5a'};
  for j = 1:3, arrow3(M(:, j), colors{j}); end
  arrow3(M * [1; 0; 1], '#000000')
end

figure('Position', [100 100 1200 450])
subplot(1, 3, 1), frame(eye(3)), title('start')
subplot(1, 3, 2), frame(rz(90)), title('turn about z')
subplot(1, 3, 3), frame(rx(90) * rz(90)), title('then about x')
```

![Figure 1](lesson.m_images/cell-003-1.png)

Blue, orange, green: the images of $e_1, e_2, e_3$. Black: the corner.

## Equations

A turn about the $z$ axis leaves $e_3$ alone and turns the other two as in the plane:

$$R_z(\theta) = \begin{bmatrix} \cos\theta & -\sin\theta & 0 \\ \sin\theta & \cos\theta & 0 \\ 0 & 0 & 1 \end{bmatrix}, \qquad R_x(\theta) = \begin{bmatrix} 1 & 0 & 0 \\ 0 & \cos\theta & -\sin\theta \\ 0 & \sin\theta & \cos\theta \end{bmatrix} \tag{1}$$

## Compute

```matlab
corner = [1; 0; 1];
fprintf('after Rz(90):        %s\n', show(rz(90) * corner, 2))
z_then_x = rx(90) * (rz(90) * corner);
x_then_z = rz(90) * (rx(90) * corner);
fprintf('z first, then x:     %s\n', show(z_then_x, 2))
fprintf('x first, then z:     %s\n', show(x_then_z, 2))
```

```text
after Rz(90):        [0 1 1]
z first, then x:     [0 -1 1]
x first, then z:     [1 1 0]
```

## Check

A rotation keeps lengths and has determinant $+1$:

```matlab
M = rx(90) * rz(90);
fprintf('length %s (was %s), det %s\n', num(norm(z_then_x)), num(norm(corner)), num(det(M)))
check(norm(rz(90) * corner - [0; 1; 1]) < 1e-12, '(0, 1, 1)')
check(norm(z_then_x - x_then_z) > 0.5, 'the order matters')
```

```text
length 1.4142 (was 1.4142), det 1
```

### Answer

After the turn about $z$ the corner is at $(0, 1, 1)$. No: turning about $z$ then $x$ and about $x$ then $z$ end in different places.

## Limits

These are turns about the coordinate axes. A turn about any axis is built in 15.10.

## Exercises

1. Write the mirror on the plane $z = 0$.
2. What is its determinant?

### Solutions

1. $\operatorname{diag}(1, 1, -1)$.
2. $-1$: orientation is reversed.

## Summary

- The three columns are the images of $e_1, e_2, e_3$.
- A rotation has one direction that stays: its axis.
- Rotations in space do not commute.
