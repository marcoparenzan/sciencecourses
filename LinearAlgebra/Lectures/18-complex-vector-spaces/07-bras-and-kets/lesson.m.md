# 18.7 Bras, kets and outer products

**Question.** What are $\langle\phi|\psi\rangle$ and $|\psi\rangle\langle\phi|$?

**You need:** 18.6. **You get:** the notation of quantum mechanics.

## The picture

The number $\langle\phi|\psi\rangle$ is a point of the complex plane, inside the unit circle for unit vectors.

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
s = sqrt(0.5);
psi = [s; 1i * s];
phi = [1; 0];
chi = [s; s];
figure('Position', [100 100 600 600])
circle()
z1 = phi' * psi; z2 = chi' * psi;
arrow([real(z1) imag(z1)], '#2a78d6', '<phi|psi>'), arrow([real(z2) imag(z2)], '#eb6834', '<chi|psi>')
axis equal, xlim([-0.2 1.2]), ylim([-0.2 1.2]), grid on, legend('Location', 'northeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

| Symbol | Object |
|---|---|
| $\lvert\psi\rangle$ | a column vector |
| $\langle\phi\rvert$ | its adjoint, a row |
| $\langle\phi\vert\psi\rangle$ | a number |
| $\lvert\psi\rangle\langle\phi\rvert$ | a matrix of rank 1 |

$$\big(|\psi\rangle\langle\phi|\big)\,|\chi\rangle = |\psi\rangle\,\langle\phi|\chi\rangle \tag{1}$$

## Compute

```matlab
M = psi * phi';
fprintf('<phi|psi> = %s\n', cx(phi' * psi))
fprintf('|psi><phi| =\n%s\n', showmc(M))
```

```text
<phi|psi> = 0.7071
|psi><phi| =
[  0.7071  0 ]
[ 0.7071i  0 ]
```

## Check

```matlab
left = M * chi;
number = phi' * chi;
check(max(abs(left - number * psi)) < 1e-12, 'associativity')
disp('a number and a matrix')
```

```text
a number and a matrix
```

### Answer

A number, the inner product, and a rank-one matrix.

## Limits

The notation hides the dimension: keep it in mind.

## Exercises

1. $\operatorname{tr}|\psi\rangle\langle\phi|$?
2. Adjoint of $|\psi\rangle\langle\phi|$?

### Solutions

1. $\langle\phi|\psi\rangle$.
2. $|\phi\rangle\langle\psi|$.

## Summary

- Bra-ket closes to a number; ket-bra opens to a matrix.
