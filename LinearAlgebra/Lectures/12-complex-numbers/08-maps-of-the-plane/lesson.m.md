# 12.8 Maps of the complex plane

**Question.** What does $z \mapsto z^2$ do to a square grid, and is it linear?

**You need:** 12.3, 2.1. **You get:** the difference between linear and non-linear maps, seen.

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
function grid_image(f, color)
  for a = linspace(0, 1, 6)
    t = linspace(0, 1, 60);
    first = f(a + 1i * t); second = f(t + 1i * a);
    plot(real(first), imag(first), 'Color', color, 'LineWidth', 0.8), hold on
    plot(real(second), imag(second), 'Color', color, 'LineWidth', 0.8)
  end
end

figure('Position', [100 100 1000 500])
subplot(1, 2, 1), grid_image(@(z) (1 + 1i) * z, '#2a78d6'), axis equal, title('(1+i) z')
subplot(1, 2, 2), grid_image(@(z) z .* z, '#eb6834'), axis equal, title('z squared')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$z \mapsto az$ is linear: straight lines stay straight and evenly spaced. $z \mapsto z^2$ is not:

$$(z+w)^2 = z^2 + w^2 + 2zw \tag{1}$$

Near a point $z_0$ it still looks like a turn and a stretch, by the number $2z_0$:

$$(z_0 + h)^2 \approx z_0^2 + 2z_0\,h \tag{2}$$

## Compute

```matlab
z0 = 0.5 + 0.5i; h = 1e-4 + 2e-4i;
fprintf('exact change  %s\n', cx((z0 + h) * (z0 + h) - z0 * z0, 8))
fprintf('linear change %s\n', cx(2 * z0 * h, 8))
```

```text
exact change  -0.00010003+0.00030004i
linear change -0.0001+0.0003i
```

## Check

```matlab
z = 1; w = 1i;
check(abs((z + w) * (z + w) - z * z - w * w) > 1, 'not additive')
check(abs((z0 + h) * (z0 + h) - z0 * z0 - 2 * z0 * h) < 2 * abs(h) * abs(h), 'error of second order')
disp('curved far away, a turn-and-stretch nearby')
```

```text
curved far away, a turn-and-stretch nearby
```

### Answer

It bends the lines into parabolas, so it is not linear; yet the curves still cross at right angles.

## Limits

At $z_0 = 0$ the linear part vanishes and angles are doubled.

## Exercises

1. Is $z \mapsto \bar z$ linear over the reals?
2. Is it multiplication by some complex number?

### Solutions

1. Yes.
2. No: it is a mirror, with determinant $-1$.

## Summary

- Linear: straight grid stays a straight grid.
- Smooth maps are linear only up close.
