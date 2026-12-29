# 10.3 Gram-Schmidt

**Question.** Turn $(1,1,0)$, $(1,0,1)$, $(0,1,1)$ into three orthonormal vectors spanning the same spaces, one at a time.

**You need:** 9.3, 10.1. **You get:** the construction of orthonormal bases.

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
a = [1; 1; 0]; b = [1; 0; 1]; c = [0; 1; 1];
unit = @(v) v / norm(v);
minus_along = @(v, q) v - dot(q, v) * q;
q1 = unit(a);
q2 = unit(minus_along(b, q1));
q3 = unit(minus_along(minus_along(c, q1), q2));

figure('Position', [100 100 1200 500])
subplot(1, 2, 1), space(1.3, 25, -35), arrow3(a, '#2a78d6'), arrow3(b, '#eb6834'), arrow3(c, '#1b9e5a'), title('before')
subplot(1, 2, 2), space(1.3, 25, -35), arrow3(q1, '#2a78d6'), arrow3(q2, '#eb6834'), arrow3(q3, '#1b9e5a'), title('after')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

Keep the first direction; from each next vector remove its shadows on those already made; rescale.

$$q_1 = \frac{a}{\lVert a\rVert}, \quad B = b - (q_1\cdot b)q_1, \quad C = c - (q_1\cdot c)q_1 - (q_2\cdot c)q_2 \tag{1}$$

## Compute

```matlab
fprintf('q1 = %s\n', show(q1, 4))
fprintf('q2 = %s\n', show(q2, 4))
fprintf('q3 = %s\n', show(q3, 4))
```

```text
q1 = [0.7071 0.7071 0]
q2 = [0.4082 -0.4082 0.8165]
q3 = [-0.5774 0.5774 0.5774]
```

## Check

```matlab
Q = [q1 q2 q3];
QtQ = Q' * Q;
fprintf('%s\n', showm(QtQ))
check(max(max(abs(QtQ - eye(3)))) < 1e-12, 'orthonormal')
check(abs(q1(1) - 1 / sqrt(2)) < 1e-12 && abs(q2(3) - 2 / sqrt(6)) < 1e-12 && abs(q3(1) + 1 / sqrt(3)) < 1e-12, 'the values of the answer')
```

```text
[ 1  0  0 ]
[ 0  1  0 ]
[ 0  0  1 ]
```

### Answer

$q_1 = (1,1,0)/\sqrt2$, $q_2 = (1,-1,2)/\sqrt6$, $q_3 = (-1,1,1)/\sqrt3$.

## Limits

If a vector depends on the earlier ones, its remainder is zero and cannot be rescaled. In floating point the plain method can lose orthogonality (10.5).

## Exercises

1. Does the order of the input matter?
2. Apply it to $(1,0)$, $(1,1)$.

### Solutions

1. Yes: the result changes.
2. $(1,0)$, $(0,1)$.

## Summary

- Remove the shadows, normalise.
- $q_1..q_k$ span the same space as the first $k$ inputs.
