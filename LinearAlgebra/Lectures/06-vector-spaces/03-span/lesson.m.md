# 6.3 Span

**Question.** With $u = (1,0,1)$ and $v = (0,1,1)$, can we build $(2,3,5)$? And $(1,1,1)$?

**You need:** 1.3, 6.2. **You get:** the subspace that some vectors generate.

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

% The planes a x + b y + c z = d (one per row), as far as they are inside the box.
function planes(rows, colors, radius, alpha)
  if nargin < 4, alpha = 0.45; end
  half = [radius * 4 / 3, radius * 4 / 3, radius];
  for n = 1:size(rows, 1)
    p = rows(n, :);
    [~, k] = max(abs(p(1:3)));                 % solve for this variable, mesh the other two
    i = mod(k, 3) + 1; j = mod(k + 1, 3) + 1;
    u = linspace(-half(i), half(i), 49); v = linspace(-half(j), half(j), 49);
    for r = 1:48
      for s = 1:48
        corners = zeros(4, 3);
        corners(:, i) = [u(r); u(r+1); u(r+1); u(r)];
        corners(:, j) = [v(s); v(s); v(s+1); v(s+1)];
        corners(:, k) = (p(4) - p(i) * corners(:, i) - p(j) * corners(:, j)) / p(k);
        corners = clip(corners, k, 1, half(k));      % cut away what is outside the box
        corners = clip(corners, k, -1, half(k));
        if size(corners, 1) > 2
          fill3(corners(:, 1)', corners(:, 2)', corners(:, 3)', colors{n}, 'FaceAlpha', alpha); hold on
        end
      end
    end
  end
end

% The part of a polygon in space (one corner per row) where direction * p(axis) <= limit.
function out = clip(polygon, axis_number, direction, limit)
  out = zeros(0, 3);
  count = size(polygon, 1);
  for i = 1:count
    p = polygon(i, :); q = polygon(mod(i, count) + 1, :);
    a = direction * p(axis_number); b = direction * q(axis_number);
    if a <= limit, out = [out; p]; end
    if (a <= limit) ~= (b <= limit)
      t = (limit - a) / (b - a);
      out = [out; p + t * (q - p)];
    end
  end
end
```

```matlab
u = [1; 0; 1]; v = [0; 1; 1];
figure('Position', [100 100 700 600])
space(4.5, 30, -70)
planes([1 1 -1 0], {'#8c8c8c'}, 4.5, 0.35)
arrow3(u, '#2a78d6', 'u'), arrow3(v, '#eb6834', 'v')
arrow3([2 3 5], '#000000', '(2, 3, 5)')
arrow3([1 1 1], '#1b9e5a', '(1, 1, 1)')
legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

The **span** of some vectors is the set of all their linear combinations:

$$\operatorname{span}(u, v) = \{\, a u + b v \,\} \tag{1}$$

It is the smallest subspace that contains them. Here it is the plane $z = x + y$.

## Compute

$w$ is in the span exactly when adding it does not raise the rank:

```matlab
function s = yes_no(value)
  if value, s = 'True'; else, s = 'False'; end
end
function inside = in_span(u, v, w)
  inside = rank([u v w]) == rank([u v]);
end

fprintf('(2, 3, 5): %s\n', yes_no(in_span(u, v, [2; 3; 5])))
fprintf('(1, 1, 1): %s\n', yes_no(in_span(u, v, [1; 1; 1])))
```

```text
(2, 3, 5): True
(1, 1, 1): False
```

## Check

```matlab
built = 2 * u + 3 * v;
fprintf('2u + 3v = %s\n', show(built, 0))
check(isequal(built, [2; 3; 5]) && in_span(u, v, [2; 3; 5]) && ~in_span(u, v, [1; 1; 1]), 'membership')
```

```text
2u + 3v = [2 3 5]
```

### Answer

$(2,3,5) = 2u + 3v$. $(1,1,1)$ cannot be built: it is off the plane $z = x+y$.

## Limits

Rank decided in floating point needs a tolerance: a vector very close to the plane may be counted in it.

## Exercises

1. What is the span of $(1, 2)$ and $(2, 4)$?
2. Can two vectors span $\mathbb{R}^3$?

### Solutions

1. The line through $(1,2)$.
2. No: at most a plane.

## Summary

- Span: all combinations.
- It is a subspace, a flat through the origin.
