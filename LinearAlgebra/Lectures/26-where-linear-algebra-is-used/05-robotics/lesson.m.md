# 26.5 Robotics

**Question.** Which joint angles bring the tip of a two-link arm to the point (1, 1.2)?

**You need:** 2.2, 13.1, 17.8.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Position of the tool | chain of homogeneous matrices | composition (3.1) |
| Joint speeds for a wanted tip speed | Jacobian | solve or pseudoinverse (17.7) |
| Positions where the arm locks | determinant of the Jacobian | determinant (11.2) |
| Sensor fusion | covariance matrices | weighted least squares (10.6) |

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
```

```matlab
tip = @(q) [cos(q(1)) + cos(q(1) + q(2)); sin(q(1)) + sin(q(1) + q(2))];
q = [0.3; 1.0];
target = [1; 1.2];
poses = q;
for k = 1:6
  J = [-sin(q(1)) - sin(q(1) + q(2)), -sin(q(1) + q(2)); cos(q(1)) + cos(q(1) + q(2)), cos(q(1) + q(2))];
  q = q + J \ (target - tip(q));
  poses(:, end + 1) = q;
end
figure('Position', [100 100 600 600])
chosen = [1 2 size(poses, 2)];
colours = {'#8c8c8c', '#eb6834', '#2a78d6'};
for k = 1:3
  pose = poses(:, chosen(k));
  last = tip(pose);
  plot([0 cos(pose(1)) last(1)], [0 sin(pose(1)) last(2)], 'o-', 'Color', colours{k}, 'LineWidth', 3), hold on
end
plot(1, 1.2, 'x', 'Color', '#000000', 'MarkerSize', 12, 'DisplayName', 'target')
axis equal, xlim([-0.5 2]), ylim([-0.3 2.2]), grid on, legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

The tip is not a linear function of the angles, but small changes are:

$$\delta p = J(q)\,\delta q, \qquad \det J = \sin q_2 \tag{1}$$

for unit links. Solve (1) for $\delta q$, move, repeat (Newton's method).

## Compute

```matlab
fprintf('angles %s and %s degrees\n', num(q(1) * 180 / pi, 2), num(q(2) * 180 / pi, 2))
fprintf('tip %s\n', show(tip(q), 6))
```

```text
angles 11.55 and 77.29 degrees
tip [1 1.2]
```

## Check

```matlab
check(norm(tip(q) - target) < 1e-9, 'on target')
disp('six linear systems')
```

```text
six linear systems
```

### Answer

About $11^\circ$ and $77^\circ$: each step solves a $2\times2$ system.

## Limits

There are two solutions (elbow up or down), and none outside reach; near a straight arm the Jacobian is singular.
