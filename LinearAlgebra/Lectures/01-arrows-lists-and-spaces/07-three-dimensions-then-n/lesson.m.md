# 1.7 Three dimensions, then n

**Question.** In a cube of 100 dimensions, what is the angle between the main diagonal and an edge?

**You need:** 1.4, 1.5. **You get:** the same rules for lists of any length, and a first surprise of many dimensions.

## The picture

In three dimensions we can still see it:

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
```

```matlab
blue = '#2a78d6'; gray = '#8c8c8c'; black = '#000000';
figure
space(1.2, 20, -65)
corners = [0 0; 1 0; 0 1; 1 1];
for k = 1:4
  x = corners(k, 1); y = corners(k, 2);
  plot3([x x], [y y], [0 1], 'Color', gray, 'LineWidth', 1)
  plot3([0 1], [x x], [y y], 'Color', gray, 'LineWidth', 1)
  plot3([x x], [0 1], [y y], 'Color', gray, 'LineWidth', 1)
end
arrow3([1 1 1], black, 'diagonal')
arrow3([1 0 0], blue, 'edge')
legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

A vector of $\mathbb{R}^n$ is a list of $n$ numbers. Sum, scaling and dot product work component by component:

$$a \cdot b = \sum_{i=1}^{n} a_i b_i, \qquad \lVert a\rVert = \sqrt{a\cdot a} \tag{1}$$

The diagonal is $(1, 1, \dots, 1)$ and an edge $(1, 0, \dots, 0)$, so

$$\cos\theta = \frac{1}{\sqrt{n}} \tag{2}$$

## Compute

```matlab
function a = angle_in_cube(dim)
  diagonal = ones(1, dim);
  edge = zeros(1, dim); edge(1) = 1;
  a = acosd(dot(diagonal, edge) / (norm(diagonal) * norm(edge)));
end
for dim = [2 3 10 100 10000]
  fprintf('n = %6d: %s degrees, diagonal length %s\n', dim, num(angle_in_cube(dim), 2), num(sqrt(dim), 2))
end
```

```text
n =      2: 45 degrees, diagonal length 1.41
n =      3: 54.74 degrees, diagonal length 1.73
n =     10: 71.57 degrees, diagonal length 3.16
n =    100: 84.26 degrees, diagonal length 10
n =  10000: 89.43 degrees, diagonal length 100
```

```matlab
dims = 1:200;
angles = zeros(1, 200);
for k = dims, angles(k) = angle_in_cube(k); end
figure
plot(dims, angles, 'Color', blue, 'LineWidth', 2)
grid on, xlabel('dimension n'), ylabel('angle (degrees)'), title('the diagonal turns away from every edge')
```

![Figure 2](lesson.m_images/cell-006-1.png)

Random directions in many dimensions are nearly at right angles to each other:

```matlab
rng(2)
for dim = [2 10 1000]
  total = 0;
  for i = 1:200
    a = randn(1, dim); b = randn(1, dim);
    total = total + abs(dot(a, b) / (norm(a) * norm(b)));
  end
  fprintf('n = %5d: mean |cos| = %s\n', dim, num(total / 200, 3))
end
```

```text
n =     2: mean |cos| = 0.664
n =    10: mean |cos| = 0.266
n =  1000: mean |cos| = 0.025
```

## Check

```matlab
check(abs(angle_in_cube(100) - acosd(0.1)) < 1e-9, 'formula (2)')
fprintf('%s\n', num(acosd(0.1), 2))
```

```text
84.26
```

### Answer

About $84.26°$: in 100 dimensions the diagonal is almost at right angles to each edge.

## Limits

We cannot draw 100 dimensions. Pictures of 2 and 3 dimensions guide us, and the dot product tells when they mislead.

## Exercises

1. What is the length of the diagonal of a unit cube in 4 dimensions?
2. Are $(1,1,1,1)$ and $(1,-1,1,-1)$ at right angles?

### Solutions

1. $\sqrt4 = 2$.
2. Yes: $1 - 1 + 1 - 1 = 0$.

## Summary

- The rules of the plane hold for lists of any length.
- Length and angle are defined by the dot product.
- In many dimensions, nearly everything is nearly at right angles.
