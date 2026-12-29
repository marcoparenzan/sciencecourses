# 9.6 Reflections

**Question.** Which mirror sends $(3,4)$ onto the $x$ axis?

**You need:** 9.5, 2.3. **You get:** reflections built from projections.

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
```

```matlab
v = [3; 4]; target = [5; 0];
d = v - target;
u = d / norm(d);
figure
plot([-2 * u(2), 6 * u(2)], [2 * u(1), -6 * u(1)], '--', 'Color', '#000000', 'LineWidth', 1, 'DisplayName', 'mirror'), hold on
arrow(v, '#2a78d6', 'v'), arrow(target, '#eb6834', 'H v')
arrow(2 * u, '#8c8c8c', 'normal u')
grid on, axis equal, xlim([-3 7]), ylim([-4 5]), legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

For a unit normal $u$, subtract twice the projection onto it:

$$H = I - 2uu^\mathsf{T} \tag{1}$$

$H$ is symmetric and orthogonal, and $H^2 = I$. To send $v$ to $w$ of the same length, take $u$ along $v - w$.

## Compute

```matlab
H = eye(2) - 2 * (u * u');
fprintf('%s\n', showm(H))
fprintf('H v = %s\n', show(H * v, 4))
```

```text
[ 0.6   0.8 ]
[ 0.8  -0.6 ]
H v = [5 0]
```

## Check

```matlab
fprintf('%s\ndet %s\n', showm(H * H), num(det(H), 2))
check(norm(H * v - target) < 1e-12, 'sends v to (5, 0)')
check(abs(det(H) + 1) < 1e-12, 'a mirror')
```

```text
[ 1  0 ]
[ 0  1 ]
det -1
```

### Answer

The mirror with normal along $v - (5,0) = (-2,4)$, the line $y = x/2$.

## Limits

The mirror preserves length, so $v$ can only be sent to vectors of length 5.

## Exercises

1. What does $H$ do to vectors at right angles to $u$?
2. What are its eigenvalues in $\mathbb{R}^n$?

### Solutions

1. Nothing.
2. $-1$ once, and $1$ with multiplicity $n-1$.

## Summary

- $H = I - 2uu^\mathsf{T}$.
- Used to zero entries of a column (10.5).
