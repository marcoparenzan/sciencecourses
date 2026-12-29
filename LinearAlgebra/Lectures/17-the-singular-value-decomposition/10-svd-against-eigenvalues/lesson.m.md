# 17.10 SVD against eigenvalues

**Question.** Can a matrix with both eigenvalues zero stretch a vector 10 times?

**You need:** 17.1, 14.5. **You get:** which tool answers which question.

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
A = [0 10; 0 0];
t = linspace(0, 2 * pi, 400);
image_of = A * [cos(t); sin(t)];
figure('Position', [100 100 800 350])
circle()
plot(image_of(1, :), image_of(2, :), 'Color', '#2a78d6', 'LineWidth', 3, 'DisplayName', 'image of the circle')
axis equal, xlim([-11 11]), ylim([-3 3]), grid on, legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

| | Eigenvalues | Singular values |
|---|---|---|
| Matrices | square | any |
| One basis or two | one, maybe skew | two, orthonormal |
| Answers | repeated application: $A^k$ | size of one application: $\|A\|$ |

They agree (in absolute value) exactly for normal matrices (18.5).

## Compute

```matlab
fprintf('eigenvalues %s\n', cx(eig(A)))
fprintf('singular values %s\n', show(svd(A), 2))
fprintf('A^2 =\n%s\n', showm(A * A))
```

```text
eigenvalues [0  0]
singular values [10 0]
A^2 =
[ 0  0 ]
[ 0  0 ]
```

## Check

```matlab
check(max(abs(eig(A))) < 1e-9 && abs(max(svd(A)) - 10) < 1e-9, '0 and 10')
check(isequal(A * [0; 1], [10; 0]), 'stretched ten times')
disp('eigenvalues do not measure size')
```

```text
eigenvalues do not measure size
```

### Answer

Yes: it sends $(0,1)$ to $(10,0)$, and then everything to zero at the second application.

## Limits

For large non-normal matrices, eigenvalues can badly mislead about short-term behaviour.

## Exercises

1. Which gives the rank reliably?
2. Which decides whether $A^k \to 0$?

### Solutions

1. The singular values.
2. The eigenvalues.

## Summary

- Eigenvalues describe the long run; singular values the single step.
