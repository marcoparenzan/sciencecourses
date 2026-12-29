# 12.4 Conjugate and division

**Question.** What is $(3+4i)/(1+2i)$?

**You need:** 12.3. **You get:** the mirror $\bar z$ and how to divide.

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
z = 3 + 4i; w = 1 + 2i;
figure('Position', [100 100 600 600])
values = [w conj(w) z/w]; colours = {'#2a78d6', '#eb6834', '#1b9e5a'}; names = {'w', 'conjugate of w', 'z / w'};
for k = 1:3, arrow([real(values(k)) imag(values(k))], colours{k}, names{k}), end
axis equal, xlim([-1 4]), ylim([-3 3]), grid on, legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

The **conjugate** $\bar w = c - di$ is the mirror image in the real axis, and

$$w\bar w = |w|^2 \tag{1}$$

is real. So to divide, multiply top and bottom by $\bar w$:

$$\frac{z}{w} = \frac{z\bar w}{|w|^2}, \qquad w \ne 0 \tag{2}$$

## Compute

```matlab
fprintf('w * conj(w) = %s\n', cx(w * conj(w)))
fprintf('z * conj(w) = %s\n', cx(z * conj(w)))
fprintf('z / w = %s\n', cx(z / w))
```

```text
w * conj(w) = 5
z * conj(w) = 11-2i
z / w = 2.2-0.4i
```

## Check

```matlab
check(abs(z / w - (2.2 - 0.4i)) < 1e-12, '11/5 - 2/5 i')
check(abs(z / w * w - z) < 1e-12, 'division undoes multiplication')
disp('quotient verified')
```

```text
quotient verified
```

### Answer

$(11 - 2i)/5 = 2.2 - 0.4i$.

## Limits

Division by zero is not defined: the movement "multiply by 0" flattens the plane and cannot be undone.

## Exercises

1. $1/i$?
2. When is $\bar z = z$?

### Solutions

1. $-i$.
2. When $z$ is real.

## Summary

- Conjugation is a mirror; $z\bar z = |z|^2$.
- Dividing undoes the turn and the stretch.
