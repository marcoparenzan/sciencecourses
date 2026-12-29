# 11.8 Change of variables: the Jacobian

**Question.** Why does the area element in polar coordinates contain an $r$?

**You need:** 11.1, the derivative. **You get:** determinants in calculus.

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
```

```matlab
figure('Position', [100 100 1000 450])
subplot(1, 2, 1)
for i = 0:4, plot([i*0.5 i*0.5], [0 pi/2], 'Color', '#8c8c8c', 'LineWidth', 1), hold on, end
for k = 0:6, plot([0 2], [k*pi/12 k*pi/12], 'Color', '#8c8c8c', 'LineWidth', 1), end
title('grid in (r, theta)'), xlabel('r'), ylabel('theta')
subplot(1, 2, 2)
th = linspace(0, pi / 2, 60);
for i = 1:4, plot(i*0.5*cos(th), i*0.5*sin(th), 'Color', '#8c8c8c', 'LineWidth', 1), hold on, end
for k = 0:6, plot([0 2*cos(k*pi/12)], [0 2*sin(k*pi/12)], 'Color', '#8c8c8c', 'LineWidth', 1), end
axis equal, title('its image')
```

![Figure 1](lesson.m_images/cell-003-1.png)

Equal rectangles become cells that grow with the distance from the origin.

## Equations

Near a point a smooth map is almost linear: its matrix is the **Jacobian** $J$ of partial derivatives, and areas scale by $\lvert\det J\rvert$. For $x = r\cos\theta$, $y = r\sin\theta$:

$$J = \begin{bmatrix}\cos\theta & -r\sin\theta\\\sin\theta & r\cos\theta\end{bmatrix}, \qquad \det J = r \tag{1}$$

so $dx\,dy = r\,dr\,d\theta$.

## Compute

```matlab
J = @(r, t) [cos(t), -r * sin(t); sin(t), r * cos(t)];
for r = [0.5 1 2]
  fprintf('r = %s: det J = %s\n', num(r), num(det(J(r, 0.7))))
end
n = 200;
r = ((0:n-1) + 0.5) * 2.0 / n;
t = ((0:n-1) + 0.5) * 2 * pi / n;
[R, T] = meshgrid(r, t);
dets = cos(T) .* (R .* cos(T)) - (-R .* sin(T)) .* sin(T);     % the determinant of J at every cell
area_of_disc = sum(dets(:)) * (2.0 / n) * (2 * pi / n);
fprintf('disc of radius 2: %s\n', num(area_of_disc))
```

```text
r = 0.5: det J = 0.5
r = 1: det J = 1
r = 2: det J = 2
disc of radius 2: 12.5664
```

## Check

```matlab
check(abs(det(J(2, 0.7)) - 2) < 1e-12, 'det = r')
check(abs(area_of_disc - 4 * pi) < 1e-6, '4 pi')
fprintf('4 pi = %s\n', num(4 * pi))
```

```text
4 pi = 12.5664
```

### Answer

Because $\det J = r$: a small rectangle $dr \times d\theta$ becomes a cell of sides $dr$ and $r\,d\theta$.

## Limits

At $r = 0$ the determinant vanishes and the coordinates are not one to one.

## Exercises

1. What is the Jacobian determinant of a linear map?
2. Of $(u,v) \mapsto (2u, 3v)$?

### Solutions

1. The determinant of its matrix, everywhere.
2. 6.

## Summary

- Locally every smooth map is a matrix.
- Its determinant is the local area factor.
