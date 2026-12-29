# 11.1 Area of a parallelogram

**Question.** By what factor does $\begin{bmatrix}3&1\\1&2\end{bmatrix}$ enlarge areas?

**You need:** 2.1, 1.8. **You get:** the determinant as an area.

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
```

```matlab
A = [3 1; 1 2];
figure
fill([0 1 1 0], [0 0 1 1], '#8c8c8c', 'FaceAlpha', 0.6, 'DisplayName', 'unit square'), hold on
fill([0 3 4 1], [0 1 3 2], '#2a78d6', 'FaceAlpha', 0.3, 'DisplayName', 'its image')
arrow(A(:, 1), '#2a78d6'), arrow(A(:, 2), '#eb6834')
grid on, axis equal, xlim([-0.5 5]), ylim([-0.5 4]), legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

The unit square becomes the parallelogram on the columns. Its signed area is the **determinant**:

$$\det\begin{bmatrix}a&b\\c&d\end{bmatrix} = ad - bc \tag{1}$$

Every region is made of small squares, so **every area** is multiplied by the same factor.

## Compute

```matlab
fprintf('det = %s\n', num(det(A), 2))
t = linspace(0, 2 * pi, 2001);
x = 3 * cos(t) + sin(t); y = cos(t) + 2 * sin(t);
area_of_image = sum(x(1:end-1) .* y(2:end) - x(2:end) .* y(1:end-1)) / 2;
fprintf('image of the unit disc: %s, that is %s times pi\n', num(area_of_image), num(area_of_image / pi))
```

```text
det = 5
image of the unit disc: 15.7079, that is 5 times pi
```

## Check

```matlab
base1 = norm(A(:, 1));
height = abs(A(1, 2) * (-1) + A(2, 2) * 3) / base1;
fprintf('base %s times height %s = %s\n', num(base1), num(height), num(base1 * height))
check(abs(base1 * height - 5) < 1e-12 && abs(det(A) - 5) < 1e-12 && abs(area_of_image / pi - 5) < 1e-4, '5')
```

```text
base 3.1623 times height 1.5811 = 5
```

### Answer

By 5.

## Limits

The determinant measures area or volume, not length: a matrix can keep areas and stretch enormously in one direction.

## Exercises

1. What is the area factor of a shear?
2. Of $2I$ in the plane?

### Solutions

1. 1.
2. 4.

## Summary

- $\lvert\det A\rvert$ is the factor on areas and volumes.
