# 22.5 Classification by projection

**Question.** Two clouds of points: along which direction are they best told apart?

**You need:** 22.2, 9.3. **You get:** Fisher's linear discriminant.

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
function c = cloud(mx, my, count)
  c = zeros(count, 2);
  for i = 1:count
    a = 2 * randn(); b = 0.5 * randn();
    c(i, :) = [mx + 0.8 * a - 0.6 * b, my + 0.6 * a + 0.8 * b];
  end
end

function S = scatter_matrix(c)
  X = c - mean(c);
  S = X' * X;
end

function a = accuracy(direction, first, second)
  threshold = (mean(first) * direction + mean(second) * direction) / 2;
  a = (sum(first * direction < threshold) + sum(second * direction >= threshold)) / 400;
end

rng(19)
first = cloud(0, 0, 200);
second = cloud(2.2, 0, 200);
gap = (mean(second) - mean(first))';
w = (scatter_matrix(first) + scatter_matrix(second)) \ gap;
w = w / norm(w);
figure('Position', [100 100 600 600])
plot(first(:, 1), first(:, 2), 'o', 'Color', '#2a78d6', 'MarkerSize', 3), hold on
plot(second(:, 1), second(:, 2), 'o', 'Color', '#eb6834', 'MarkerSize', 3)
arrow(3 * w, '#000000', 'discriminant direction')
axis equal, legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

Maximise the separation of the projected means against the spread:

$$w \propto S_W^{-1}(\mu_2 - \mu_1) \tag{1}$$

Then classify by comparing $w^\mathsf{T}x$ with a threshold: a hyperplane.

## Compute

```matlab
straight = gap / norm(gap);
fprintf('accuracy along the means: %s, along Fisher: %s\n', num(accuracy(straight, first, second), 3), num(accuracy(w, first, second), 3))
```

```text
accuracy along the means: 0.743, along Fisher: 0.913
```

## Check

```matlab
check(accuracy(w, first, second) > 0.85 && accuracy(w, first, second) > accuracy(straight, first, second) + 0.1, 'clearly better than the line of the means')
disp('the shape of the clouds matters')
```

```text
the shape of the clouds matters
```

### Answer

Not along the line joining the means, but along that line corrected by the inverse scatter matrix.

## Limits

It assumes clouds of similar shape separable by a flat boundary.

## Exercises

1. When is $w$ parallel to $\mu_2 - \mu_1$?
2. The boundary in 3D?

### Solutions

1. When $S_W$ is a multiple of $I$.
2. A plane.

## Summary

- A classifier can be one dot product.
