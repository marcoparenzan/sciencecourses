# 12.6 Powers and roots

**Question.** Which numbers have $z^5 = 1$?

**You need:** 12.3. **You get:** de Moivre's rule and the roots of unity.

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

% A complex number as a+bi, or a list of them, with at most this many decimals.
function s = cx(z, digits)
  if nargin < 2, digits = 4; end
  if numel(z) > 1
    s = '[';
    for k = 1:numel(z)
      if k > 1, s = [s '  ']; end
      s = [s cx(z(k), digits)];
    end
    s = [s ']'];
    return
  end
  re = num(real(z), digits); im = num(imag(z), digits);
  if strcmp(im, '0'), s = re; return, end
  if strcmp(im, '1'), unit = 'i'; elseif strcmp(im, '-1'), unit = '-i'; else, unit = [im 'i']; end
  if strcmp(re, '0'), s = unit; elseif unit(1) == '-', s = [re unit]; else, s = [re '+' unit]; end
end

function circle(radius, centre, color, width)
  if nargin < 1, radius = 1; end
  if nargin < 2, centre = [0 0]; end
  if nargin < 3, color = '#8c8c8c'; end
  if nargin < 4, width = 1; end
  t = linspace(0, 2 * pi, 241);
  plot(centre(1) + radius * cos(t), centre(2) + radius * sin(t), 'Color', color, 'LineWidth', width); hold on
end
```

```matlab
roots_of_one = exp(2i * pi * (0:4) / 5);
figure('Position', [100 100 600 600])
circle()
for r = roots_of_one, arrow([real(r) imag(r)], '#2a78d6'), end
closed = [roots_of_one roots_of_one(1)];
plot(real(closed), imag(closed), '--', 'Color', '#eb6834', 'DisplayName', 'regular pentagon')
axis equal, grid on, legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

From "lengths multiply, angles add":

$$\big(r(\cos\theta + i\sin\theta)\big)^n = r^n(\cos n\theta + i\sin n\theta) \tag{1}$$

So $z^n = 1$ needs $r = 1$ and $n\theta$ a whole number of turns:

$$z_k = \cos\frac{2\pi k}{n} + i\sin\frac{2\pi k}{n}, \qquad k = 0, \dots, n-1 \tag{2}$$

## Compute

```matlab
fprintf('%s\n', cx(roots_of_one, 3))
fprintf('sum of the roots = %s\n', cx(sum(roots_of_one), 3))
```

```text
[1  0.309+0.951i  -0.809+0.588i  -0.809-0.588i  0.309-0.951i]
sum of the roots = 0
```

## Check

```matlab
for r = roots_of_one, check(abs(r^5 - 1) < 1e-12, 'fifth power is 1'), end
check(abs(sum(roots_of_one)) < 1e-12, 'they sum to zero')
disp('five roots')
```

```text
five roots
```

### Answer

The five corners of a regular pentagon on the unit circle, one of them at 1.

## Limits

$z^n = a$ has $n$ solutions for $a \ne 0$: there is no single "the" $n$-th root.

## Exercises

1. The roots of $z^4 = 1$?
2. One square root of $i$?

### Solutions

1. $1, i, -1, -i$.
2. $(1+i)/\sqrt2$.

## Summary

- Powers multiply the angle.
- The roots of unity are evenly spaced on the circle.
