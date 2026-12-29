# 12.9 Elimination with complex numbers

**Question.** Solve $x + iy = 2$, $ix + y = 0$.

**You need:** 5.1, 12.4. **You get:** the same methods over complex numbers.

## The picture

The unknowns are two points of the plane; the matrix (1) is a turn mixed into each equation.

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
A = [1 1i; 1i 1];
b = [2; 0];
x = A \ b;
figure('Position', [100 100 600 600])
values = [x(1) x(2) 1i*x(2)]; colours = {'#2a78d6', '#eb6834', '#1b9e5a'}; names = {'x', 'y', 'i y'};
for k = 1:3, arrow([real(values(k)) imag(values(k))], colours{k}, names{k}), end
axis equal, xlim([-1.5 2.5]), ylim([-2 2]), grid on, legend('Location', 'northeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$\begin{bmatrix}1&i\\i&1\end{bmatrix}\begin{bmatrix}x\\y\end{bmatrix} = \begin{bmatrix}2\\0\end{bmatrix} \tag{1}$$

Subtract $i$ times row 1 from row 2: the second pivot is $1 - i\cdot i = 2$ and the right side $-2i$. So $y = -i$ and $x = 2 - iy = 1$.

## Compute

```matlab
fprintf('x, y = %s\n', cx(x))
real_system = [1 0 0 -1; 0 1 1 0; 0 -1 1 0; 1 0 0 1];
fprintf('as four real unknowns: %s\n', show(real_system \ [2; 0; 0; 0], 4))
```

```text
x, y = [1  -i]
as four real unknowns: [1 0 0 -1]
```

## Check

```matlab
residual = A * x - b;
check(norm(residual) < 1e-12, 'A x = b')
check(abs(x(1) - 1) < 1e-12 && abs(x(2) + 1i) < 1e-12, 'x = 1, y = -i')
disp('solved')
```

```text
solved
```

### Answer

$x = 1$, $y = -i$.

## Limits

A complex system of size $n$ is a real one of size $2n$ with a special block shape.

## Exercises

1. The determinant of the matrix?
2. Is $\begin{bmatrix}1&i\\i&-1\end{bmatrix}$ invertible?

### Solutions

1. $2$.
2. No: the determinant is $-1 - i^2 = 0$.

## Summary

- Elimination, pivots and determinants work unchanged.
- The real form doubles the size.
