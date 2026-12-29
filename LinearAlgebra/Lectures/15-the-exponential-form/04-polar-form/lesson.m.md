# 15.4 The polar form r·e^(iθ)

**Question.** What is $(1+i)^{20}$?

**You need:** 15.3, 12.6. **You get:** the form in which products are easy.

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
powers = a .^ (0:8);
figure('Position', [100 100 600 600])
plot(real(powers), imag(powers), 'o-', 'Color', '#2a78d6', 'DisplayName', 'powers of 1+i')
axis equal, grid on, legend('Location', 'southeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$z = r e^{i\theta}, \qquad r = |z|,\ \theta = \arg z \tag{1}$$

$$z_1 z_2 = r_1 r_2 e^{i(\theta_1+\theta_2)}, \qquad z^n = r^n e^{in\theta} \tag{2}$$

Here $1+i = \sqrt2 e^{i\pi/4}$, so $(1+i)^{20} = 2^{10}e^{5\pi i} = -1024$.

## Compute

```matlab
polar_form = abs(a)^20 * exp(1i * 20 * angle(a));
fprintf('r = %s, theta = %s degrees\n', num(abs(a)), num(rad2deg(angle(a))))
fprintf('(1+i)^20 = %s\n', cx(polar_form, 6))
```

```text
r = 1.4142, theta = 45 degrees
(1+i)^20 = -1024
```

## Check

```matlab
product = 1;
for k = 1:20, product = product * a; end
check(product == -1024, 'twenty products')
check(abs(polar_form - product) < 1e-9, 'polar form agrees')
disp('-1024')
```

```text
-1024
```

### Answer

$-1024$.

## Limits

Sums are not easy in polar form: convert to $a+bi$ to add.

## Exercises

1. $\ln$ of $-1$?
2. Is it unique?

### Solutions

1. $i\pi$.
2. No: add any multiple of $2\pi i$.

## Summary

- Polar form turns products into sums of angles.
