# 26.17 Positioning and surveying

**Question.** Where is a receiver whose distances from three beacons are known?

**You need:** 10.6, 17.7.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Satellite and radio positioning | Jacobian of the distances | repeated least squares (10.6) |
| Adjusting a survey network | design matrix | weighted least squares (10.7) |
| Camera calibration | homogeneous system | SVD null vector (17.4) |
| Tracking a moving object | state and covariance | Kalman filter |

## The picture

```matlab
% Helpers of this lesson
function check(condition, what)
  if ~condition, error('check failed: %s', what); end
end

% A number with at most this many decimals.
function s = num(x, digits)
  if nargin < 2, digits = 4; end
  s = sprintf('%.*f', digits, x * (1 + 4 * eps));     % ties go away from zero, as in the C# lessons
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

function circle(radius, centre, color, width)
  if nargin < 1, radius = 1; end
  if nargin < 2, centre = [0 0]; end
  if nargin < 3, color = '#8c8c8c'; end
  if nargin < 4, width = 1; end
  t = linspace(0, 2 * pi, 241);
  plot(centre(1) + radius * cos(t), centre(2) + radius * sin(t), 'Color', color, 'LineWidth', width); hold on
end
```

```matlab
beacons = [0 0; 10 0; 0 10];
truth = [3 4];
measured = sqrt(sum((truth - beacons) .^ 2, 2));
p = [8 8];
path = p;
for k = 1:6
  d = p - beacons;
  lengths = sqrt(sum(d .^ 2, 2));
  J = d ./ lengths;
  r = measured - lengths;
  p = p + ((J' * J) \ (J' * r))';
  path(end + 1, :) = p;
end
figure('Position', [100 100 600 600])
for i = 1:3
  circle(measured(i), beacons(i, :))
  plot(beacons(i, 1), beacons(i, 2), 'o', 'Color', '#000000', 'MarkerSize', 8)
end
plot(path(:, 1), path(:, 2), 'o-', 'Color', '#2a78d6', 'DisplayName', 'iterations')
axis equal, xlim([-2 12]), ylim([-2 12]), legend('Location', 'northeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

Linearise the distances about the current guess and solve in the least squares sense:

$$J\,\delta = r, \qquad J^\mathsf{T}J\,\delta = J^\mathsf{T} r \tag{1}$$

The rows of $J$ are the unit vectors from the beacons to the guess.

## Compute

```matlab
fprintf('distances %s\n', show(measured, 3))
fprintf('position %s\n', show(p, 6))
```

```text
distances [5 8.062 6.708]
position [3 4]
```

## Check

```matlab
check(norm(p - truth) < 1e-9, 'found (3, 4)')
disp('located')
```

```text
located
```

### Answer

At $(3, 4)$, where the three circles meet.

## Limits

Real measurements have noise, and satellite receivers must also solve for the error of their own clock: one more unknown.
