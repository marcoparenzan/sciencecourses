# 11.2 Sign and orientation

**Question.** What does a negative determinant mean?

**You need:** 11.1, 2.3. **You get:** orientation.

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
shape = [0 1 1 0.4 0.4 0; 0 0 0.4 0.4 2 2];
figure('Position', [100 100 900 450])
matrices = {[3 1; 1 2], [1 3; 2 1]};
for k = 1:2
  M = matrices{k};
  subplot(1, 2, k)
  image_of = M * shape;
  fill(image_of(1, :), image_of(2, :), '#8c8c8c', 'FaceAlpha', 0.5), hold on
  arrow(M(:, 1), '#2a78d6'), arrow(M(:, 2), '#eb6834')
  axis equal, grid on, xlim([-1 7]), ylim([-1 6]), title(sprintf('det = %.0f', det(M)))
end
```

![Figure 1](lesson.m_images/cell-003-1.png)

In the first, going from blue to orange is counterclockwise, as for $e_1, e_2$. In the second it is clockwise: the letter is mirrored.

## Equations

$$\det[a\;b] = -\det[b\;a] \tag{1}$$

Positive: orientation kept. Negative: reversed. Zero: flattened.

## Compute

```matlab
fprintf('det [a b] = %.0f, det [b a] = %.0f\n', det([3 1; 1 2]), det([1 3; 2 1]))
names = {'rotation', 'mirror', 'projection'}; matrices = {[0 -1; 1 0], [1 0; 0 -1], [1 0; 0 0]};
for k = 1:3
  fprintf('%s: %s\n', names{k}, num(det(matrices{k}), 0))
end
```

```text
det [a b] = 5, det [b a] = -5
rotation: 1
mirror: -1
projection: 0
```

## Check

```matlab
check(abs(det([3 1; 1 2]) - 5) < 1e-12 && abs(det([1 3; 2 1]) + 5) < 1e-12, 'sign flips with the order')
disp('swapping the columns changes the sign')
```

```text
swapping the columns changes the sign
```

### Answer

The movement reverses orientation: it contains a mirror.

## Limits

In space the sign says whether a right-handed frame stays right-handed.

## Exercises

1. What is the determinant of the mirror $-I$ in space?
2. And of $-I$ in the plane?

### Solutions

1. $-1$.
2. $+1$: a half turn.

## Summary

- The sign of $\det$ is orientation.
