# 15.10 Rotations in 3D: axis, angle, Rodrigues' formula

**Question.** Where does $(1,0,0)$ go under a turn of $120^\circ$ about $(1,1,1)$?

**You need:** 15.9. **You get:** a rotation from its axis and angle.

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
function R = rot(axis_of, angle_of)
  n = axis_of / norm(axis_of);
  N = [0 -n(3) n(2); n(3) 0 -n(1); -n(2) n(1) 0];
  R = eye(3) + sin(angle_of) * N + (1 - cos(angle_of)) * (N * N);
end

t = linspace(0, 2 * pi / 3, 60);
path_of = zeros(3, 60);
for k = 1:60, path_of(:, k) = rot([1 1 1], t(k)) * [1; 0; 0]; end
figure('Position', [100 100 700 600])
space(1.1, 30, 20)
plot3(path_of(1, :), path_of(2, :), path_of(3, :), 'Color', '#8c8c8c', 'LineWidth', 2)
arrow3([1 1 1], '#000000', 'axis'), arrow3([1 0 0], '#2a78d6', 'start'), arrow3(path_of(:, end), '#eb6834', 'end')
legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

For a unit axis $n$, let $N x = n \times x$. Since $N^3 = -N$, the series collapses:

$$R = e^{\theta N} = I + \sin\theta\, N + (1 - \cos\theta)\,N^2 \tag{1}$$

The angle can be recovered from $\operatorname{tr}R = 1 + 2\cos\theta$.

## Compute

```matlab
R = rot([1 1 1], 2 * pi / 3);
fprintf('R =\n%s\n', showm(R))
fprintf('angle from the trace: %s\n', num(rad2deg(acos((trace(R) - 1) / 2)), 2))
```

```text
R =
[ 0  0  1 ]
[ 1  0  0 ]
[ 0  1  0 ]
angle from the trace: 120
```

## Check

```matlab
n = 1 / sqrt(3);
N = [0 -n n; n 0 -n; -n n 0];
check(max(max(abs(R - expm(2 * pi / 3 * N)))) < 1e-12, 'Rodrigues = exponential')
check(norm(R * [1; 0; 0] - [0; 1; 0]) < 1e-12, 'x goes to y')
disp('the axes are permuted')
```

```text
the axes are permuted
```

### Answer

To $(0,1,0)$: that turn permutes the three axes.

## Limits

Axis and angle are not unique at $0^\circ$, and jump at $180^\circ$; software often uses quaternions.

## Exercises

1. Trace of a half turn?
2. Do turns about different axes commute?

### Solutions

1. $-1$.
2. In general no.

## Summary

- Every rotation of space has an axis and an angle.
