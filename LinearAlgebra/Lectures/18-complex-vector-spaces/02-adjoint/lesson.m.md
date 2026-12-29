# 18.2 The adjoint

**Question.** Which matrix moves $A$ from one side of the inner product to the other?

**You need:** 18.1, 5.5. **You get:** $A^\dagger$.

## The picture

For $1\times1$ it is the conjugate: the mirror image.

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
a = 1 + 2i;
figure('Position', [100 100 600 600])
arrow([real(a) imag(a)], '#2a78d6', 'a'), arrow([real(a) -imag(a)], '#eb6834', 'adjoint of a')
plot([-1 3], [0 0], 'Color', '#8c8c8c')
axis equal, xlim([-1 3]), ylim([-2.5 2.5]), grid on, legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$A^\dagger = \bar A^\mathsf{T}, \qquad \langle u, Av\rangle = \langle A^\dagger u, v\rangle \tag{1}$$

$$(AB)^\dagger = B^\dagger A^\dagger, \qquad (A^\dagger)^\dagger = A \tag{2}$$

## Compute

```matlab
A = [1+2i, 3; 1i, 4-1i];
fprintf('A =\n%s\n', showmc(A))
fprintf('adjoint =\n%s\n', showmc(A'))
```

```text
A =
[ 1+2i    3 ]
[    i  4-i ]
adjoint =
[ 1-2i   -i ]
[    3  4+i ]
```

## Check

```matlab
u = [1; 1i];
v = [2 - 1i; 3];
left = u' * (A * v);
right = (A' * u)' * v;
fprintf('%s and %s\n', cx(left), cx(right))
check(abs(left - right) < 1e-12, 'moves across')
```

```text
12-10i and 12-10i
```

### Answer

The conjugate transpose $A^\dagger$.

## Limits

In other inner products (9.8) the adjoint is a different matrix.

## Exercises

1. Adjoint of $iI$?
2. Is $A^\dagger A$ Hermitian?

### Solutions

1. $-iI$.
2. Yes.

## Summary

- The adjoint is transpose plus conjugate.
