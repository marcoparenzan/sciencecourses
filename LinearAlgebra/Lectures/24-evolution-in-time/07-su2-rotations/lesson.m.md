# 24.7 SU(2) and rotations of space

**Question.** What happens to a spin after a rotation by $360^\circ$?

**You need:** 24.3, 15.10. **You get:** the two-to-one link between $2\times2$ unitaries and rotations.

## The picture

```matlab
% Helpers of this lesson
function check(condition, what)
  if ~condition, error('check failed: %s', what); end
end

% A number with at most this many decimals.
function s = num(x, digits)
  if nargin < 2, digits = 4; end
  s = sprintf('%.*f', digits, x * (1 + 4 * eps));     % ties go away from zero, as in the C# lessons
  if any(s == '.'), s = regexprep(s, '\.?0+$', ''); end
  if strcmp(s, '-0'), s = '0'; end
end

% A matrix, one row per line, with the columns aligned.
function s = showm(A, digits)
  if nargin < 2, digits = 4; end
  if size(A, 2) == 0, s = '[no columns]'; return, end
  width = zeros(1, size(A, 2));
  for i = 1:size(A, 1)
    for j = 1:size(A, 2), width(j) = max(width(j), length(num(A(i, j), digits))); end
  end
  s = '';
  for i = 1:size(A, 1)
    if i > 1, s = [s sprintf('\n')]; end
    s = [s '['];
    for j = 1:size(A, 2)
      t = num(A(i, j), digits);
      s = [s ' ' repmat(' ', 1, width(j) - length(t) + (j > 1)) t];
    end
    s = [s ' ]'];
  end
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

% A complex matrix, one row per line, with the columns aligned.
function s = showmc(A, digits)
  if nargin < 2, digits = 4; end
  width = zeros(1, size(A, 2));
  for i = 1:size(A, 1)
    for j = 1:size(A, 2), width(j) = max(width(j), length(cx(A(i, j), digits))); end
  end
  s = '';
  for i = 1:size(A, 1)
    if i > 1, s = [s sprintf('\n')]; end
    s = [s '['];
    for j = 1:size(A, 2)
      t = cx(A(i, j), digits);
      s = [s ' ' repmat(' ', 1, width(j) - length(t) + (j > 1)) t];
    end
    s = [s ' ]'];
  end
end
```

```matlab
t = linspace(0, 720, 361);
figure('Position', [100 100 800 450])
plot(t, cosd(t / 2), 'Color', '#2a78d6', 'LineWidth', 2, 'DisplayName', 'spin amplitude: period 720°'), hold on
plot(t, cosd(t), 'Color', '#eb6834', 'LineWidth', 2, 'DisplayName', 'vector component: period 360°')
xlabel('angle, degrees'), legend('Location', 'southwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

The rotation by $\theta$ about $n$ acts on spinors by

$$U = e^{-i\theta\, n\cdot\sigma/2} \tag{1}$$

and on the Bloch vector by the $3\times3$ rotation $R$ with $U(v\cdot\sigma)U^\dagger = (Rv)\cdot\sigma$. $U$ and $-U$ give the same $R$.

## Compute

```matlab
function r = rotation_of(u)
  sigma = {[0 1; 1 0], [0, -1i; 1i, 0], [1 0; 0 -1]};
  r = zeros(3, 3);
  for j = 1:3
    turned = u * sigma{j} * u';
    for i = 1:3
      r(i, j) = real(trace(sigma{i} * turned)) / 2;
    end
  end
end

X = [0 1; 1 0];
Y = [0, -1i; 1i, 0];
Z = [1 0; 0 -1];
n = [1 1 1] / sqrt(3);
G = n(1) * X + n(2) * Y + n(3) * Z;
U = @(theta) expm(-1i * theta / 2 * G);
fprintf('R for 120 degrees =\n%s\n', showm(rotation_of(U(2 * pi / 3))))
fprintf('U(2 pi) =\n%s\n', showmc(U(2 * pi)))
```

```text
R for 120 degrees =
[ 0  0  1 ]
[ 1  0  0 ]
[ 0  1  0 ]
U(2 pi) =
[ -1   0 ]
[  0  -1 ]
```

## Check

```matlab
once = U(2 * pi); twice = U(4 * pi);
check(real(once(1, 1)) < -0.999999, '-I after one turn')
check(abs(twice(1, 1) - 1) < 1e-9, 'I after two')
check(max(max(abs(rotation_of(U(2 * pi / 3)) - [0 0 1; 1 0 0; 0 1 0]))) < 1e-9, 'axes permuted')
disp('two unitaries for each rotation')
```

```text
two unitaries for each rotation
```

### Answer

Its state vector changes sign; only after $720^\circ$ does it return.

## Limits

The sign is invisible on one isolated spin; it shows in interference with a part that was not rotated.

## Exercises

1. $U(\pi)$ about $z$?
2. $\det U$?

### Solutions

1. $-iZ$.
2. 1.

## Summary

- $2\times2$ unitaries of determinant 1 cover the rotations twice.
