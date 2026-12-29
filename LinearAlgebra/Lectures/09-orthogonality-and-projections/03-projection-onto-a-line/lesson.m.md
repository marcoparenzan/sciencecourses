# 9.3 Projection onto a line

**Question.** Which multiple of $a = (1,2,2)$ is closest to $b = (1,1,1)$, and how far is it?

**You need:** 1.5, 9.2. **You get:** the projection matrix of a line.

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
```

```matlab
a = [1; 2; 2]; b = [1; 1; 1];
xhat = dot(a, b) / dot(a, a);
p = xhat * a;
figure('Position', [100 100 700 600])
space(1.6, 18, -20)
plot3([-1 1.5], [-2 3], [-2 3], 'Color', '#8c8c8c', 'LineWidth', 1)
arrow3(b, '#000000', 'b'), arrow3(p, '#2a78d6', 'p')
quiver3(p(1), p(2), p(3), b(1) - p(1), b(2) - p(2), b(3) - p(3), 0, 'Color', '#eb6834', 'LineWidth', 2, 'DisplayName', 'e = b - p')
legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

The error $e = b - \hat x a$ is shortest when it is at right angles to $a$: $a \cdot (b - \hat x a) = 0$, so

$$\hat x = \frac{a^\mathsf{T}b}{a^\mathsf{T}a}, \qquad p = \hat x\,a = P b, \qquad P = \frac{a a^\mathsf{T}}{a^\mathsf{T}a} \tag{1}$$

## Compute

```matlab
P = a * a' / dot(a, a);
fprintf('x = %s\n', num(xhat))
fprintf('9 P =\n%s\n', showm(9 * P))
e = b - p;
fprintf('distance = %s\n', num(norm(e)))
```

```text
x = 0.5556
9 P =
[ 1  2  2 ]
[ 2  4  4 ]
[ 2  4  4 ]
distance = 0.4714
```

## Check

No other multiple is closer:

```matlab
distance = @(t) norm(b - t * a);
for t = [xhat - 0.1, xhat, xhat + 0.1]
  fprintf('t = %s: %s\n', num(t, 3), num(distance(t)))
end
check(distance(xhat) < distance(xhat - 1e-3) && distance(xhat) < distance(xhat + 1e-3), 'minimum')
check(abs(xhat - 5.0 / 9) < 1e-12 && abs(norm(e) - sqrt(2) / 3) < 1e-12, '5/9 and sqrt(2)/3')
```

```text
t = 0.456: 0.5588
t = 0.556: 0.4714
t = 0.656: 0.5588
```

### Answer

$\tfrac59 a$, at distance $\sqrt2/3 \approx 0.471$.

## Limits

The formula needs $a \neq 0$. The matrix depends only on the line, not on the length of $a$.

## Exercises

1. Project $(3,4)$ onto $(1,0)$.
2. What is the rank of $P$?

### Solutions

1. $(3,0)$.
2. 1.

## Summary

- Closest point: make the error perpendicular.
- $P = aa^\mathsf{T}/a^\mathsf{T}a$.
