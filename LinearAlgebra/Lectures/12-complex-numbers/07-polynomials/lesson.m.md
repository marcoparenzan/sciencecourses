# 12.7 Polynomials and their roots

**Question.** Where are the roots of $z^3 - z^2 + z - 1$?

**You need:** 12.6. **You get:** why complex numbers make every polynomial split.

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
r = roots([1 -1 1 -1]);
figure('Position', [100 100 600 600])
circle()
plot(real(r), imag(r), 'o', 'Color', '#000000', 'MarkerSize', 9, 'DisplayName', 'roots')
axis equal, xlim([-1.6 1.6]), ylim([-1.6 1.6]), grid on, legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

**Fundamental theorem of algebra.** A polynomial of degree $n \ge 1$ has exactly $n$ complex roots, counted with multiplicity:

$$p(z) = c\,(z - z_1)(z - z_2)\cdots(z - z_n) \tag{1}$$

If the coefficients are real, $p(\bar z) = \overline{p(z)}$: roots come in **mirror pairs**. Here $z^3 - z^2 + z - 1 = (z-1)(z^2+1)$.

## Compute

```matlab
fprintf('%s\n', cx(r, 3))
fprintf('rebuilt coefficients: %s\n', show(real(poly(r)), 3))
```

```text
[i  1  -i]
rebuilt coefficients: [1 -1 1 -1]
```

## Check

```matlab
for k = 1:numel(r), check(abs(polyval([1 -1 1 -1], r(k))) < 1e-9, 'root'), end
for z = [1 1i -1i], check(any(abs(r - z) < 1e-9), '1, i, -i'), end
disp('three roots')
```

```text
three roots
```

### Answer

At $1$, $i$ and $-i$.

## Limits

The theorem says the roots exist, not that a formula finds them: from degree 5 they are computed numerically, often as eigenvalues (13.2).

## Exercises

1. Roots of $z^2 - 2z + 2$?
2. Can a real cubic have no real root?

### Solutions

1. $1 \pm i$.
2. No: non-real roots come in pairs.

## Summary

- Degree $n$, $n$ roots.
- Real coefficients give conjugate pairs.
