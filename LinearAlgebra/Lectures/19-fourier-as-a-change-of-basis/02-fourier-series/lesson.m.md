# 19.2 Fourier series as coordinates

**Question.** How much of $\sin 3x$ is there in a square wave?

**You need:** 19.1, 10.1. **You get:** coefficients by projection.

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

% The integral of f from a to b by Simpson's rule.
function s = simpson(f, a, b)
  steps = 2000;
  y = f(linspace(a, b, steps + 1));
  s = (y(1) + y(end) + 4 * sum(y(2:2:end-1)) + 2 * sum(y(3:2:end-2))) * (b - a) / steps / 3;
end
```

```matlab
x = linspace(0, 2 * pi, 600);
figure('Position', [100 100 800 450])
plot(x, 2 * (x < pi) - 1, 'Color', '#8c8c8c', 'LineWidth', 2, 'DisplayName', 'square wave'), hold on
counts = [1 3 10];
colours = {'#2a78d6', '#eb6834', '#1b9e5a'};
for c = 1:3
  total = zeros(size(x));
  for k = 0:counts(c) - 1
    total = total + 4 / (pi * (2 * k + 1)) * sin((2 * k + 1) * x);
  end
  plot(x, total, 'Color', colours{c}, 'DisplayName', sprintf('%d terms', counts(c)))
end
legend('Location', 'southwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

With orthogonal directions, each coordinate is a projection:

$$b_k = \frac{\langle f, \sin kx\rangle}{\langle \sin kx, \sin kx\rangle} = \frac1\pi\int_0^{2\pi} f(x)\sin kx\,dx \tag{1}$$

For the square wave $b_k = 4/(\pi k)$ for odd $k$, 0 for even.

## Compute

```matlab
b = zeros(1, 7);
for k = 1:7
  b(k) = (simpson(@(v) sin(k * v), 0, pi) - simpson(@(v) sin(k * v), pi, 2 * pi)) / pi;
end
fprintf('b1..b7 = %s\n', show(b))
```

```text
b1..b7 = [1.2732 0.0000 0.4244 0.0000 0.2546 0.0000 0.1819]
```

## Check

```matlab
check(abs(b(3) - 4 / (3 * pi)) < 1e-6 && abs(b(2)) < 1e-6, 'b3 and b2')
disp('b3 = 4/(3 pi)')
```

```text
b3 = 4/(3 pi)
```

### Answer

$4/(3\pi) \approx 0.4244$.

## Limits

At a jump the partial sums overshoot by about 9 % of the jump, however many terms (Gibbs).

## Exercises

1. The average of the square wave: which coefficient?
2. Why no cosines here?

### Solutions

1. The constant term, 0.
2. The wave is odd.

## Summary

- A Fourier coefficient is a shadow on one wave.
