# 15.6 x' = Ax: the solution is e^(At)x₀

**Question.** Where is the point at $t = 1$ if $x' = y$, $y' = x$ and it starts at $(1,0)$?

**You need:** 15.5, 14.1. **You get:** linear systems of differential equations.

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
```

```matlab
A = [0 1; 1 0];
figure('Position', [100 100 600 600])
for x = -2:0.5:2
  for y = -2:0.5:2
    v = A * [x; y];
    plot([x x + 0.12 * v(1)], [y y + 0.12 * v(2)], 'Color', '#8c8c8c', 'LineWidth', 1), hold on
  end
end
t = linspace(0, 1, 60);
path_of = zeros(2, 60);
for k = 1:60, path_of(:, k) = expm(t(k) * A) * [1; 0]; end
plot(path_of(1, :), path_of(2, :), 'Color', '#2a78d6', 'LineWidth', 2, 'DisplayName', 'from (1,0)')
axis equal, legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$x' = Ax,\ x(0) = x_0 \quad\Longrightarrow\quad x(t) = e^{At}x_0 \tag{1}$$

With eigenvectors, each coordinate grows alone:

$$x(t) = \sum_k c_k e^{\lambda_k t} v_k, \qquad x_0 = \sum_k c_k v_k \tag{2}$$

Here $\lambda = \pm 1$ and $x(t) = (\cosh t, \sinh t)$.

## Compute

```matlab
last = path_of(:, end);
fprintf('x(1) = %s\n', show(last))
[s, y] = ode45(@(s, y) A * y, [0 1], [1; 0], odeset('RelTol', 1e-9, 'AbsTol', 1e-12));
fprintf('by stepping: %s\n', show(y(end, :)))
```

```text
x(1) = [1.5431 1.1752]
by stepping: [1.5431 1.1752]
```

## Check

```matlab
check(abs(last(1) - cosh(1)) < 1e-12 && abs(last(2) - sinh(1)) < 1e-12, 'cosh, sinh')
check(abs(y(end, 1) - last(1)) < 1e-4, 'the numerical solver agrees')
disp('solved')
```

```text
solved
```

### Answer

At $(\cosh 1, \sinh 1) \approx (1.5431, 1.1752)$.

## Limits

Formula (1) needs constant coefficients.

## Exercises

1. Start at $(1,1)$: what path?
2. At $(1,-1)$?

### Solutions

1. $e^t(1,1)$, outward along the line.
2. $e^{-t}(1,-1)$, towards the origin.

## Summary

- Eigen-directions are the straight paths; the rest are combinations.
