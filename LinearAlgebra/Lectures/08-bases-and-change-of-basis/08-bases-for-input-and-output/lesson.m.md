# 8.8 Different bases for input and output

**Question.** The map $\begin{bmatrix}1&0&1\\0&1&1\end{bmatrix}$ takes space to the plane. Is there a choice of bases that makes its matrix as simple as possible?

**You need:** 2.7, 7.2, 8.5. **You get:** the freedom of two bases.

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

% A basis of the null space: one column for each free variable, which is 1 while the other free ones are 0.
function N = special_solutions(A)
  [R, pivots] = rref(A);
  free = [];
  for c = 1:size(A, 2)
    if ~any(pivots == c), free = [free c]; end
  end
  N = zeros(size(A, 2), numel(free));
  for k = 1:numel(free)
    N(free(k), k) = 1;
    for i = 1:numel(pivots), N(pivots(i), k) = -R(i, free(k)); end
  end
end
```

```matlab
A = [1 0 1; 0 1 1];
N = special_solutions(A); n = N(:, 1);

figure('Position', [100 100 700 600])
space(2, 22, -55)
arrow3([1 0 0], '#2a78d6', 'v1')
arrow3([0 1 0], '#eb6834', 'v2')
arrow3(n, '#1b9e5a', 'v3, sent to zero')
legend('Location', 'northwest'), title('an input basis fitted to the map')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

With the input basis $V$ and the output basis $W$, the matrix of the map is

$$M = W^{-1}AV \tag{1}$$

Choose $v_3$ in the null space, so its column is zero; choose $w_1 = Av_1$, $w_2 = Av_2$, so the first two columns are $(1,0)$ and $(0,1)$:

$$M = \begin{bmatrix}1&0&0\\0&1&0\end{bmatrix} \tag{2}$$

## Compute

```matlab
fprintf('null direction: %s\n', show(n, 2))
V = [[1; 0; 0] [0; 1; 0] n];
W = [A * [1; 0; 0], A * [0; 1; 0]];
M = inv(W) * (A * V);
fprintf('%s\n', showm(M))
```

```text
null direction: [-1 -1 1]
[ 1  0  0 ]
[ 0  1  0 ]
```

## Check

```matlab
check(det(V) ~= 0, 'V is a basis')
check(isequal(M, [1 0 0; 0 1 0]), 'identity and zeros')
fprintf('rank of A: %d = number of ones\n', rank(A))
```

```text
rank of A: 2 = number of ones
```

### Answer

Yes: a 2×2 identity and a column of zeros. In general $I_r$ and zeros, with $r$ the rank.

## Limits

With free choice of both bases only the rank survives. Asking for **orthonormal** bases keeps more information: the singular values (17.3).

## Exercises

1. What is the simplest form of an invertible 3×3 matrix?
2. And of a projection of rank 1 in the plane, with two different bases?

### Solutions

1. $I$.
2. $\operatorname{diag}(1, 0)$.

## Summary

- Two spaces, two bases: $W^{-1}AV$.
- Fitted bases reduce any matrix to its rank.
