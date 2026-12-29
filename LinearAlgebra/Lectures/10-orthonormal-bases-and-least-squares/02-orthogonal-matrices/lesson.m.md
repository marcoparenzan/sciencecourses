# 10.2 Orthogonal matrices: rigid movements

**Question.** Is $\begin{bmatrix}0.6&-0.8\\0.8&0.6\end{bmatrix}$ a rigid movement? Which one?

**You need:** 10.1, 2.4. **You get:** the matrices that keep lengths.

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
Q = [0.6 -0.8; 0.8 0.6];
figure('Position', [100 100 900 450])
subplot(1, 2, 1), transformed_grid(eye(2), 2), arrow([1 0], '#2a78d6'), arrow([0 1], '#eb6834'), axis equal, xlim([-3.5 3.5]), ylim([-3.5 3.5]), title('before')
subplot(1, 2, 2), transformed_grid(Q, 2), arrow(Q(:, 1), '#2a78d6'), arrow(Q(:, 2), '#eb6834'), axis equal, xlim([-3.5 3.5]), ylim([-3.5 3.5]), title('after Q')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$Q$ square with orthonormal columns is **orthogonal**:

$$Q^\mathsf{T}Q = I, \qquad Q^{-1} = Q^\mathsf{T} \tag{1}$$

Then $(Qx)\cdot(Qy) = x\cdot y$: lengths and angles are kept. $\det Q = +1$ (a rotation) or $-1$ (it includes a mirror).

## Compute

```matlab
angle_of_q = atan2d(Q(2, 1), Q(1, 1));
fprintf('Q^T Q =\n%s\n', showm(Q' * Q))
fprintf('det = %s, angle = %s degrees\n', num(det(Q)), num(angle_of_q, 2))
```

```text
Q^T Q =
[ 1  0 ]
[ 0  1 ]
det = 1, angle = 53.13 degrees
```

## Check

```matlab
rng(11)
for k = 1:100
  x = randn(2, 1); y = randn(2, 1);
  check(abs(dot(Q * x, Q * y) - dot(x, y)) < 1e-10, 'dot products kept')
end
check(abs(det(Q) - 1) < 1e-12 && abs(angle_of_q - 53.13) < 0.01, 'a rotation by 53.13')
```

### Answer

Yes: a rotation by $53.13°$.

## Limits

A tall matrix with orthonormal columns has $Q^\mathsf{T}Q = I$ but $QQ^\mathsf{T} \neq I$: the latter is a projection.

## Exercises

1. Is a permutation matrix orthogonal?
2. Is a product of orthogonal matrices orthogonal?

### Solutions

1. Yes.
2. Yes: $(Q_1Q_2)^\mathsf{T}(Q_1Q_2) = I$.

## Summary

- Orthogonal: $Q^{-1} = Q^\mathsf{T}$.
- Rotations and reflections.
