# 3.8 The transpose and what it reverses

**Question.** Is there a way to move a matrix from one side of a dot product to the other?

**You need:** 1.5, 3.2. **You get:** the transpose and its defining property.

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

% The square grid of side 1, after the 2 by 2 matrix A has moved it.
function transformed_grid(A, extent, color, width)
  if nargin < 2, extent = 3; end
  if nargin < 3, color = '#8c8c8c'; end
  if nargin < 4, width = 0.8; end
  for k = -extent:extent
    p = A * [k k; -extent extent];
    plot(p(1, :), p(2, :), 'Color', color, 'LineWidth', width); hold on
    p = A * [-extent extent; k k];
    plot(p(1, :), p(2, :), 'Color', color, 'LineWidth', width);
  end
end
```

```matlab
A = [1 1; 0 1];
At = A';
blue = '#2a78d6'; orange = '#eb6834';

figure('Position', [100 100 900 450])
subplot(1, 2, 1), transformed_grid(A, 2), arrow(A(:, 1), blue), arrow(A(:, 2), orange), axis equal, xlim([-4.5 4.5]), ylim([-4.5 4.5]), title('A: shear to the right')
subplot(1, 2, 2), transformed_grid(At, 2), arrow(At(:, 1), blue), arrow(At(:, 2), orange), axis equal, xlim([-4.5 4.5]), ylim([-4.5 4.5]), title('transpose: shear upwards')
```

![Figure 1](lesson.m_images/cell-003-1.png)

The transpose is **not** the inverse: it is another movement, tied to the first through lengths and angles.

## Equations

$A^\mathsf{T}$ exchanges rows and columns: $(A^\mathsf{T})_{ij} = A_{ji}$. Its property is

$$(Ax)\cdot y = x \cdot (A^\mathsf{T}y) \tag{1}$$

and it reverses products:

$$(AB)^\mathsf{T} = B^\mathsf{T}A^\mathsf{T} \tag{2}$$

A matrix with $A^\mathsf{T} = A$ is **symmetric** (16.1).

## Compute

```matlab
x = [2; 3]; y = [-1; 4];
fprintf('(A x).y  = %d\n', dot(A * x, y))
fprintf('x.(At y) = %d\n', dot(x, At * y))
B = [2 0; 1 3];
fprintf('(AB)t =\n%s\n', showm((A * B)'))
fprintf('Bt At =\n%s\n', showm(B' * At))
fprintf('At A =\n%s\n', showm(At * A))
```

```text
(A x).y  = 7
x.(At y) = 7
(AB)t =
[ 3  1 ]
[ 3  3 ]
Bt At =
[ 3  1 ]
[ 3  3 ]
At A =
[ 1  1 ]
[ 1  2 ]
```

## Check

```matlab
rng(6)
for i = 1:100
  u = randn(2, 1); v = randn(2, 1);
  check(abs(dot(A * u, v) - dot(u, At * v)) < 1e-9, 'formula (1)')
end
check(isequal((A * B)', B' * At), 'formula (2)')
disp('both hold')
```

```text
both hold
```

### Answer

Yes: it arrives on the other side as the transpose.

## Limits

With complex numbers the right partner is the conjugate transpose (18.2).

## Exercises

1. Transpose a $2\times3$ matrix: what shape?
2. Why is $A^\mathsf{T}A$ always symmetric?

### Solutions

1. $3 \times 2$.
2. $(A^\mathsf{T}A)^\mathsf{T} = A^\mathsf{T}A$ by (2).

## Summary

- Rows become columns.
- It moves a matrix across a dot product.
- It reverses the order of a product, like the inverse.
