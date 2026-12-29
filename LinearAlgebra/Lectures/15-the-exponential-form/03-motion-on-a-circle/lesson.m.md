# 15.3 e^(iθ) = cos θ + i sin θ, as motion on a circle

**Question.** What is $e^{i\pi}$?

**You need:** 15.2, 12.3. **You get:** Euler's formula, seen.

## The picture

Add the terms $(i\pi)^k/k!$ as arrows, head to tail. Each is the previous one turned by a quarter.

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
sums = 0; term = 1;
for k = 0:9
  sums = [sums sums(end) + term];
  term = term * 1i * pi / (k + 1);
end
figure('Position', [100 100 700 600])
circle()
plot(real(sums), imag(sums), 'o-', 'Color', '#2a78d6', 'DisplayName', 'partial sums')
plot(-1, 0, 'o', 'Color', '#000000', 'MarkerSize', 10, 'DisplayName', '-1')
axis equal, xlim([-4.5 2.5]), ylim([-2.5 3.8]), grid on, legend('Location', 'west')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

A point $z(\theta) = e^{i\theta}$ obeys

$$z' = i z, \qquad z(0) = 1 \tag{1}$$

The velocity is the position turned by a quarter: always at right angles to it, of length 1. So the point runs round the unit circle at unit speed:

$$e^{i\theta} = \cos\theta + i\sin\theta \tag{2}$$

## Compute

```matlab
z = exp(1i * pi);
fprintf('e^(i pi) = %s\n', cx(z, 10))
```

```text
e^(i pi) = -1
```

## Check

```matlab
for th = linspace(-7, 7, 29)
  check(abs(exp(1i * th) - complex(cos(th), sin(th))) < 1e-12, 'Euler')
end
check(abs(z + 1) < 1e-12, 'minus one')
disp('half a turn')
```

```text
half a turn
```

### Answer

$e^{i\pi} = -1$: half a turn starting at 1.

## Limits

$\theta$ is in radians: only then is the speed 1.

## Exercises

1. $e^{i\pi/2}$?
2. $\cos\theta$ with exponentials?

### Solutions

1. $i$.
2. $(e^{i\theta} + e^{-i\theta})/2$.

## Summary

- An imaginary exponent is rotation.
