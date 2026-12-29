# 2.4 Rotations

**Question.** A clock hand reaches from the centre to $(2, 0)$. Where is its tip after a turn of $60°$ counterclockwise?

**You need:** 2.1, sine and cosine. **You get:** the rotation matrix, derived by reading its columns.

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
function R = rotation(deg), R = [cosd(deg) -sind(deg); sind(deg) cosd(deg)]; end
blue = '#2a78d6'; orange = '#eb6834'; gray = '#8c8c8c';
R30 = rotation(30);

figure('Position', [100 100 900 450])
subplot(1, 2, 1), transformed_grid(eye(2)), arrow([1 0], blue), arrow([0 1], orange), axis equal, xlim([-4.5 4.5]), ylim([-4.5 4.5]), title('before')
subplot(1, 2, 2), transformed_grid(R30), arrow(R30(:, 1), blue), arrow(R30(:, 2), orange), axis equal, xlim([-4.5 4.5]), ylim([-4.5 4.5]), title('turned by 30 degrees')
```

![Figure 1](lesson.m_images/cell-003-1.png)

The grid turns as a rigid body: squares stay squares of the same size.

## Equations

Turn the basis arrows by $\theta$: $e_1$ lands on $(\cos\theta, \sin\theta)$ and $e_2$ on $(-\sin\theta, \cos\theta)$. These are the columns:

$$R(\theta) = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix} \tag{1}$$

Turning by $\alpha$ and then by $\beta$ is turning by $\alpha + \beta$. Turning back is $R(-\theta)$, the transpose of $R(\theta)$.

## Compute

```matlab
tip = rotation(60) * [2; 0];
fprintf('tip: %s\n', show(tip, 4))

figure
t = linspace(0, 2*pi, 200);
plot(2 * cos(t), 2 * sin(t), 'Color', gray, 'LineWidth', 0.8), hold on
for deg = 0:30:330
  arrow(rotation(deg) * [2; 0], '#cccccc', '', [0 0], 1)
end
arrow([2 0], blue, 'start')
arrow(tip, orange, 'after 60 degrees')
axis equal, legend('Location', 'southwest')
```

```text
tip: [1 1.7321]
```

![Figure 2](lesson.m_images/cell-005-1.png)

## Check

Length is kept, the angle is the one asked, and $R^\mathsf{T} R = I$:

```matlab
R = rotation(60);
fprintf('length %s, angle %s\n', num(norm(tip)), num(atan2d(tip(2), tip(1))))
fprintf('%s\n', showm(R' * R))
check(abs(tip(1) - 1) < 1e-12 && abs(tip(2) - sqrt(3)) < 1e-12, '(1, sqrt 3)')
```

```text
length 2, angle 60
[ 1  0 ]
[ 0  1 ]
```

### Answer

At $(1, \sqrt3) \approx (1, 1.732)$.

## Limits

A rotation of the plane turns about the origin. In space the axis matters and the order of two turns does too (2.8).

## Exercises

1. Turn $(4, 3)$ by $90°$.
2. What is $R(180°)$?

### Solutions

1. $(-3, 4)$.
2. $-I$: every arrow is reversed.

## Summary

- The columns of $R(\theta)$ are the turned basis arrows.
- Rotations keep lengths, angles and orientation.
- $R(\theta)^{-1} = R(\theta)^\mathsf{T} = R(-\theta)$.
