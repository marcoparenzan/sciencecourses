# 15.5 The exponential of a matrix

**Question.** What is $e^{\theta J}$ for the quarter turn $J$?

**You need:** 15.2, 12.1. **You get:** $e^A$.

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
J = [0 -1; 1 0];
figure('Position', [100 100 600 600])
circle()
angles = [0 0.5 1 1.5]; colours = {'#8c8c8c', '#2a78d6', '#eb6834', '#1b9e5a'};
for k = 1:4
  E = expm(angles(k) * J);
  arrow(E(:, 1), colours{k}, sprintf('θ = %s', num(angles(k))))
end
axis equal, xlim([-0.3 1.4]), ylim([-0.3 1.4]), grid on, legend('Location', 'northeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$e^A = \sum_{k=0}^\infty \frac{A^k}{k!} \tag{1}$$

If $A = S\Lambda S^{-1}$ then $e^A = S e^\Lambda S^{-1}$. Since $J^2 = -I$, the series of $\theta J$ splits into cosine and sine:

$$e^{\theta J} = \cos\theta\, I + \sin\theta\, J \tag{2}$$

## Compute

```matlab
t = 1;
fprintf('e^J =\n%s\n', showm(expm(J)))
total = eye(2); term = eye(2);
for k = 1:20
  term = (1.0 / k) * (term * J);
  total = total + term;
end
fprintf('20 terms of the series =\n%s\n', showm(total))
```

```text
e^J =
[ 0.5403  -0.8415 ]
[ 0.8415   0.5403 ]
20 terms of the series =
[ 0.5403  -0.8415 ]
[ 0.8415   0.5403 ]
```

## Check

```matlab
R = [cos(t) -sin(t); sin(t) cos(t)];
check(max(max(abs(expm(J) - R))) < 1e-12, 'rotation')
check(max(max(abs(total - R))) < 1e-12, 'series')
disp('the rotation by theta')
```

```text
the rotation by theta
```

### Answer

The rotation by $\theta$ radians.

## Limits

$e^A$ is **not** the matrix of the exponentials of the entries.

## Exercises

1. $e^0$ for the zero matrix?
2. $\det e^A$?

### Solutions

1. $I$.
2. $e^{\operatorname{tr}A}$, never zero.

## Summary

- The exponential of a generator of turns is a turn.
