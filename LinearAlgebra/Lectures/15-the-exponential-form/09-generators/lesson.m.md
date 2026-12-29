# 15.9 Generators of rotations: antisymmetric matrices

**Question.** Why is $e^A$ a rotation when $A^\mathsf{T} = -A$?

**You need:** 15.5, 10.2. **You get:** rotations as exponentials of velocities.

## The picture

$x' = Ax$ with $A$ antisymmetric moves every point at right angles to its position.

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

function arrow3(v, color, label)
  if nargin < 3, label = ''; end
  quiver3(0, 0, 0, v(1), v(2), v(3), 0, 'Color', color, 'LineWidth', 2, 'DisplayName', label);
  hold on
end

% 3-D axes: a box of half side radius, seen from this direction.
function space(radius, elevation, azimuth)
  hold on
  view(azimuth + 90, elevation);
  xlim(radius * 4 / 3 * [-1 1]); ylim(radius * 4 / 3 * [-1 1]); zlim(radius * [-1 1]);
  grid on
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
```

```matlab
A = [0 -3 2; 3 0 -1; -2 1 0];
t = linspace(0, 2 * pi / sqrt(14), 90);
path_of = zeros(3, 90);
for k = 1:90, path_of(:, k) = expm(t(k) * A) * [2; 0; 0]; end
figure('Position', [100 100 700 600])
space(2.2, 25, -50)
plot3(path_of(1, :), path_of(2, :), path_of(3, :), 'Color', '#2a78d6', 'LineWidth', 2)
arrow3([1 2 3] * 0.6, '#000000', 'axis (1,2,3)')
arrow3([2 0 0], '#eb6834', 'start')
legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$x^\mathsf{T}Ax = 0 \;\Rightarrow\; \frac{d}{dt}|x|^2 = 0 \tag{1}$$

and $(e^A)^\mathsf{T} e^A = e^{-A}e^{A} = I$, with $\det e^A = e^{\operatorname{tr}A} = 1$: a rotation.

## Compute

```matlab
R = expm(A);
fprintf('R = e^A =\n%s\n', showm(R))
fprintf('det R = %s\n', num(det(R)))
fprintf('A (1,2,3) = %s\n', show(A * [1; 2; 3], 2))
```

```text
R = e^A =
[ -0.6949   0.7135  0.0893 ]
[  -0.192  -0.3038  0.9332 ]
[   0.693   0.6313  0.3481 ]
det R = 1
A (1,2,3) = [0 0 0]
```

## Check

```matlab
check(max(max(abs(R' * R - eye(3)))) < 1e-10, 'orthogonal')
check(abs(det(R) - 1) < 1e-10, 'no mirror')
check(norm(A * [1; 2; 3]) == 0, 'axis')
disp('a rotation about (1,2,3)')
```

```text
a rotation about (1,2,3)
```

### Answer

Because $e^A$ keeps lengths and has determinant 1.

## Limits

Mirrors are orthogonal but are not exponentials of real matrices: their determinant is $-1$.

## Exercises

1. Diagonal of an antisymmetric matrix?
2. How many free numbers in size 3?

### Solutions

1. Zeros.
2. Three: the angular velocity.

## Summary

- Antisymmetric matrices are rates of turning.
