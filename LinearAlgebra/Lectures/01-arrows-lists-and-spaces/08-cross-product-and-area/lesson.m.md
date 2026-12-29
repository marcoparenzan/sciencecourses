# 1.8 The cross product and oriented area

**Question.** What is the area of the parallelogram with sides $a = (1, 2, 0)$ and $b = (0, 1, 2)$, and which way does it face?

**You need:** 1.5, 1.7. **You get:** a product of two vectors of space that is a third vector.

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
```

```matlab
a = [1 2 0]; b = [0 1 2];
c = cross(a, b);
blue = '#2a78d6'; orange = '#eb6834'; gray = '#8c8c8c'; black = '#000000';

figure
space(3, 22, -20)
arrow3(a, blue, 'a'), arrow3(b, orange, 'b'), arrow3(c, black, 'a x b')
ab = a + b;
plot3([a(1) ab(1) b(1)], [a(2) ab(2) b(2)], [a(3) ab(3) b(3)], 'Color', gray, 'LineWidth', 1)
legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$a \times b = \begin{bmatrix} a_2 b_3 - a_3 b_2 \\ a_3 b_1 - a_1 b_3 \\ a_1 b_2 - a_2 b_1 \end{bmatrix} \tag{1}$$

It is at right angles to $a$ and to $b$, and its length is the area of the parallelogram:

$$\lVert a \times b \rVert = \lVert a\rVert\,\lVert b\rVert \sin\theta \tag{2}$$

Its direction follows the right hand: fingers from $a$ to $b$, thumb along $a\times b$. Therefore $b \times a = -(a\times b)$.

In the plane only the third component is left, a number with a sign: the **oriented area** $a_1 b_2 - a_2 b_1$.

## Compute

```matlab
fprintf('a x b = %s\n', show(c, 0))
fprintf('area = %s\n', num(norm(c)))
fprintf('b x a = %s\n', show(cross(b, a), 0))
```

```text
a x b = [4 -2 1]
area = 4.5826
b x a = [-4 2 -1]
```

## Check

Right angles, and the area again from lengths and angle:

```matlab
cosine = dot(a, b) / (norm(a) * norm(b));
area = norm(a) * norm(b) * sqrt(1 - cosine^2);
fprintf('a.c = %d, b.c = %d, area from the angle = %s\n', dot(a, c), dot(b, c), num(area))
check(dot(a, c) == 0 && dot(b, c) == 0 && abs(area - norm(c)) < 1e-12, 'cross product')
```

```text
a.c = 0, b.c = 0, area from the angle = 4.5826
```

### Answer

The area is $\sqrt{21} \approx 4.583$; the parallelogram faces along $(4, -2, 1)$.

## Limits

A cross product with these properties exists in 3 dimensions (and, in another form, in 7). Area and volume in any dimension come from the determinant (11.1).

## Exercises

1. Compute $(1,0,0)\times(0,1,0)$.
2. What is $a \times a$?

### Solutions

1. $(0, 0, 1)$.
2. Zero: the parallelogram is flat.

## Summary

- $a \times b$ is at right angles to both, with length equal to the area.
- The order gives the orientation.
- In the plane, $a_1 b_2 - a_2 b_1$ is the signed area: it returns as the determinant.
