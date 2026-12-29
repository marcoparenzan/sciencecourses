# 12.3 Product: lengths multiply, angles add

**Question.** What does multiplication by $1+i$ do to the plane?

**You need:** 12.2. **You get:** the geometry of the product.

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
```

```matlab
a = 1 + 1i;
xs = [0 2 2 0 0]; ys = [0 0 1 1 0];
corners = a * (xs + 1i * ys);
figure('Position', [100 100 600 600])
fill(xs, ys, '#2a78d6', 'FaceAlpha', 0.3, 'DisplayName', 'a rectangle'), hold on
fill(real(corners), imag(corners), '#eb6834', 'FaceAlpha', 0.3, 'DisplayName', 'times 1+i')
axis equal, xlim([-2 3]), ylim([-1 4]), grid on, legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$(a+bi)(c+di) = (ac - bd) + (ad + bc)i \tag{1}$$

from which

$$|zw| = |z|\,|w|, \qquad \arg(zw) = \arg z + \arg w \tag{2}$$

Multiplying by $w$ **turns by $\arg w$ and stretches by $|w|$**.

## Compute

```matlab
fprintf('|1+i| = %s, angle = %s\n', num(abs(a)), num(rad2deg(angle(a)), 2))
fprintf('(2+i)(1+i) = %s\n', cx((2 + 1i) * a))
```

```text
|1+i| = 1.4142, angle = 45
(2+i)(1+i) = 1+3i
```

## Check

Fifty random pairs obey (2):

```matlab
rng(1)
for k = 1:50
  z = complex(randn, randn); w = complex(randn, randn);
  check(abs(abs(z * w) - abs(z) * abs(w)) < 1e-12, 'lengths multiply')
  turned = abs(z * w) * exp(1i * (angle(z) + angle(w)));
  check(abs(z * w / turned - 1) < 1e-12, 'angles add')
end
check(abs(abs(a) - sqrt(2)) < 1e-12 && abs(rad2deg(angle(a)) - 45) < 1e-12, 'sqrt 2, 45 degrees')
disp('lengths multiply, angles add')
```

```text
lengths multiply, angles add
```

### Answer

A turn by $45^\circ$ and a stretch by $\sqrt2$.

## Limits

This product exists in the plane. There is no such product of arrows in space.

## Exercises

1. $(1+i)^2$?
2. Which $w$ turns by $90^\circ$ and doubles?

### Solutions

1. $2i$.
2. $2i$.

## Summary

- Lengths multiply, angles add.
- Multiplication by a number is a turn and a stretch.
