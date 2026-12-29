# 9.9 Cauchy-Schwarz and the triangle inequality

**Question.** Can two arrows of length 3 and 4 add up to an arrow of length 8?

**You need:** 1.4, 9.3. **You get:** the two inequalities behind all estimates.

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
t = linspace(0, 2 * pi, 200);
figure
plot(4 * cos(t), 4 * sin(t), 'Color', '#8c8c8c', 'LineWidth', 1, 'DisplayName', 'length 4'), hold on
plot(4 + 3 * cos(t), 3 * sin(t), 'Color', '#2a78d6', 'LineWidth', 1, 'DisplayName', 'tip of a + b')
arrow([4 0], '#000000', 'a')
arrow([1.5 2.598], '#eb6834', 'b, length 3', [4 0])
grid on, axis equal, xlim([-5 9]), ylim([-5 5]), legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

The tip of the sum runs on the blue circle: between 1 and 7 from the origin.

## Equations

$$\lvert u \cdot v\rvert \le \lVert u\rVert\,\lVert v\rVert \tag{1}$$

It is $\lVert\text{projection}\rVert \le \lVert u\rVert$. From it,

$$\lVert u + v\rVert \le \lVert u\rVert + \lVert v\rVert \tag{2}$$

with equality only when the arrows point the same way.

## Compute

```matlab
longest = 0; shortest = Inf;
for deg = 0:360
  len = norm([4 + 3 * cosd(deg), 3 * sind(deg)]);
  longest = max(longest, len); shortest = min(shortest, len);
end
fprintf('length of a + b between %s and %s\n', num(shortest), num(longest))
```

```text
length of a + b between 1 and 7
```

## Check

```matlab
rng(10)
for k = 1:1000
  u = randn(5, 1); v = randn(5, 1);
  check(abs(dot(u, v)) <= norm(u) * norm(v) + 1e-12, 'Cauchy-Schwarz')
  check(norm(u + v) <= norm(u) + norm(v) + 1e-12, 'triangle')
end
check(abs(longest - 7) < 1e-12 && abs(shortest - 1) < 1e-12, 'between 1 and 7')
```

### Answer

No: at most 7.

## Limits

The random test illustrates; the proof is (1), for every inner product.

## Exercises

1. When is (1) an equality?
2. Prove that the correlation coefficient lies in $[-1,1]$.

### Solutions

1. When one vector is a multiple of the other.
2. It is $u\cdot v/(\lVert u\rVert\lVert v\rVert)$ for the centred data: apply (1).

## Summary

- $|u\cdot v| \le |u||v|$.
- The straight path is the shortest.
