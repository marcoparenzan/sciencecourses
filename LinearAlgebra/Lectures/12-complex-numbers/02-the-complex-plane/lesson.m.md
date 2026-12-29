# 12.2 The complex plane

**Question.** What is the distance between $3+4i$ and $-1+i$?

**You need:** 12.1, 1.4. **You get:** complex numbers as points; modulus and argument.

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
```

```matlab
z = 3 + 4i; w = -1 + 1i;
figure('Position', [100 100 600 600])
arrow([real(z) imag(z)], '#2a78d6', 'z = 3+4i'), arrow([real(w) imag(w)], '#eb6834', 'w = -1+i')
plot([real(w) real(z)], [imag(w) imag(z)], '--', 'Color', '#8c8c8c')
axis equal, xlim([-3 5]), ylim([-2 5]), xlabel('real part'), ylabel('imaginary part'), grid on, legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

The number $z = a + bi$ is the point $(a, b)$. Its **modulus** is its length, its **argument** the angle from the positive real axis:

$$|z| = \sqrt{a^2 + b^2}, \qquad \arg z = \operatorname{atan2}(b, a) \tag{1}$$

Addition is the addition of arrows, and $|z - w|$ is the distance of the two points.

## Compute

```matlab
fprintf('|z| = %s, arg z = %s degrees\n', num(abs(z)), num(rad2deg(angle(z)), 2))
fprintf('z + w = %s\n', cx(z + w))
fprintf('|z - w| = %s\n', num(abs(z - w)))
```

```text
|z| = 5, arg z = 53.13 degrees
z + w = 2+5i
|z - w| = 5
```

## Check

```matlab
check(abs(z) == 5 && abs(abs(z - w) - 5) < 1e-12, 'both lengths are 5')
check(abs(z + w) <= abs(z) + abs(w), 'triangle inequality')
disp('distance 5')
```

```text
distance 5
```

### Answer

5, the length of $z - w = 4 + 3i$.

## Limits

The argument is defined only up to whole turns, and $0$ has none.

## Exercises

1. Which numbers have $|z| = 1$?
2. Argument of $-2$?

### Solutions

1. The unit circle.
2. $180^\circ$.

## Summary

- A complex number is a point, or an arrow.
- Modulus is length; argument is angle.
