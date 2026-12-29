# 18.1 The inner product needs a conjugate

**Question.** What is the length of the vector $(1, i)$?

**You need:** 12.4, 1.4. **You get:** lengths and angles with complex entries.

## The picture

Each entry is an arrow in its own complex plane; the squared length adds their squared moduli.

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
figure('Position', [100 100 900 450])
subplot(1, 2, 1), circle(), arrow([1 0], '#2a78d6'), axis equal, xlim([-1.3 1.3]), ylim([-1.3 1.3]), title('first entry: 1')
subplot(1, 2, 2), circle(), arrow([0 1], '#eb6834'), axis equal, xlim([-1.3 1.3]), ylim([-1.3 1.3]), title('second entry: i')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

Without conjugate, $1^2 + i^2 = 0$: a non-zero vector of length zero. The right product is

$$\langle u, v\rangle = \sum_k \bar u_k v_k, \qquad |v|^2 = \langle v, v\rangle = \sum_k |v_k|^2 \ge 0 \tag{1}$$

It satisfies $\langle u, v\rangle = \overline{\langle v, u\rangle}$. Here the conjugate is on the **first** vector.

## Compute

```matlab
v = [1; 1i];
w = [1; -1i];
fprintf('without conjugate: %s\n', cx(v(1) * v(1) + v(2) * v(2)))
fprintf('<v, v> = %s, length %s\n', cx(v' * v), num(norm(v)))
fprintf('<v, w> = %s\n', cx(v' * w))
```

```text
without conjugate: 0
<v, v> = 2, length 1.4142
<v, w> = 0
```

## Check

```matlab
check(abs(norm(v) - sqrt(2)) < 1e-12, 'sqrt 2')
check(v' * w == 0, 'orthogonal')
rng(6)
a = randn(2, 1) + 1i * randn(2, 1);
b = randn(2, 1) + 1i * randn(2, 1);
check(abs(a' * b - conj(b' * a)) < 1e-12, 'conjugate symmetry')
disp('length sqrt 2')
```

```text
length sqrt 2
```

### Answer

$\sqrt2$.

## Limits

Mathematics books often conjugate the second vector instead; physics conjugates the first, as here.

## Exercises

1. $\langle iv, v\rangle$?
2. Normalise $(3, 4i)$.

### Solutions

1. $-i|v|^2$.
2. $(0.6, 0.8i)$.

## Summary

- Conjugate one side, or lengths make no sense.
