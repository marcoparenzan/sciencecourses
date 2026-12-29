# 9.8 Inner products other than the dot product

**Question.** Can $(2,1)$ and $(2,-1)$ be "at right angles"?

**You need:** 1.5, 6.1. **You get:** that angle and length are a choice.

## The picture

With the product $\langle u, v\rangle = u_1v_1 + 4u_2v_2$ the unit "circle" is an ellipse:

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
plot(cos(t), sin(t) / 2, 'Color', '#2a78d6', 'LineWidth', 2, 'DisplayName', 'length 1'), hold on
arrow([2 1], '#eb6834', '(2, 1)'), arrow([2 -1], '#1b9e5a', '(2, -1)')
grid on, axis equal, xlim([-1.5 3]), ylim([-1.5 1.5]), legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

An **inner product** is linear in each entry, symmetric, and positive: $\langle v, v\rangle > 0$ for $v \ne 0$. In $\mathbb{R}^n$ each one is

$$\langle u, v\rangle = u^\mathsf{T} M v \tag{1}$$

with $M$ symmetric positive definite (16.5). For functions, an integral:

$$\langle f, g\rangle = \int_a^b f(x)\,g(x)\,dx \tag{2}$$

## Compute

```matlab
M = [1 0; 0 4];
product = @(u, v) u * M * v';
x = linspace(0, 2 * pi, 2001);
fprintf('<(2,1),(2,-1)> = %d, dot = %d\n', product([2 1], [2 -1]), dot([2 1], [2 -1]))
sc = trapz(x, sin(x) .* cos(x));
parts = strsplit(sprintf('%.2E', sc), 'E');
fprintf('<sin, cos> = %sE%+d, <sin, sin> = %s\n', regexprep(parts{1}, '\.?0+$', ''), str2double(parts{2}), num(trapz(x, sin(x).^2)))
```

```text
<(2,1),(2,-1)> = 0, dot = 3
<sin, cos> = -4.69E-16, <sin, sin> = 3.1416
```

## Check

```matlab
check(product([2 1], [2 -1]) == 0 && abs(sc) < 1e-10, 'orthogonal')
disp('orthogonal in their own products')
```

```text
orthogonal in their own products
```

### Answer

Yes, in the product $u_1v_1 + 4u_2v_2$, though not in the ordinary one.

## Limits

In relativity one uses a product that is not positive; it is not an inner product in this sense.

## Exercises

1. What is the length of $(0,1)$ in the product above?
2. Is $u_1v_1 - u_2v_2$ an inner product?

### Solutions

1. 2.
2. No: $(0,1)$ would have negative square length.

## Summary

- Choose an inner product and you have lengths, angles and projections.
- Functions have them too: the door to Fourier (19.1).
