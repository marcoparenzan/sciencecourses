# 17.4 The four subspaces again, with orthonormal bases

**Question.** Give orthonormal bases of the four subspaces of $\begin{bmatrix}1&2\\2&4\\3&6\end{bmatrix}$.

**You need:** 7.6, 17.3. **You get:** all four at once.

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

% An orthonormal basis of the column space: Gram-Schmidt, applied twice, on the pivot columns.
function Q = gram_basis(A)
  [~, pivots] = rref(A);
  Q = [];
  for j = pivots
    v = A(:, j);
    for again = 1:2
      for k = 1:size(Q, 2), v = v - (Q(:, k)' * v) * Q(:, k); end
    end
    Q = [Q v / norm(v)];
  end
end

function circle(radius, centre, color, width)
  if nargin < 1, radius = 1; end
  if nargin < 2, centre = [0 0]; end
  if nargin < 3, color = '#8c8c8c'; end
  if nargin < 4, width = 1; end
  t = linspace(0, 2 * pi, 241);
  plot(centre(1) + radius * cos(t), centre(2) + radius * sin(t), 'Color', color, 'LineWidth', width); hold on
end

% Thin SVD with a fixed choice of signs: the largest component of each left singular vector is positive.
function [U, s, V] = svd_signed(A)
  [U, D, V] = svd(A, 'econ');
  s = diag(D)';
  for j = 1:numel(s)
    sizes = abs(U(:, j));
    lead = find(sizes >= max(sizes) - 1e-9, 1);
    if U(lead, j) < 0
      U(:, j) = -U(:, j);
      V(:, j) = -V(:, j);
    end
  end
end
```

```matlab
A = [1 2; 2 4; 3 6];
[U, S, V] = svd_signed(A);
figure('Position', [100 100 600 600])
v1 = V(:, 1); v2 = V(:, 2);
arrow(v1, '#2a78d6', 'row space'), arrow(v2, '#eb6834', 'null space')
circle()
axis equal, xlim([-1.4 1.4]), ylim([-1.4 1.4]), legend('Location', 'southeast'), title('the input plane')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

With $r$ non-zero singular values:

| Space | Basis |
|---|---|
| row space | $v_1, \dots, v_r$ |
| null space | $v_{r+1}, \dots, v_n$ |
| column space | $u_1, \dots, u_r$ |
| left null space | $u_{r+1}, \dots, u_m$ |

## Compute

```matlab
r = sum(S > 1e-9);
u1 = U(:, 1);
fprintf('singular values %s, rank %d\n', show(S), r)
fprintf('row space %s, null space %s\n', show(v1), show(v2))
fprintf('column space %s\n', show(u1))
fprintf('left null space:\n%s\n', showm(gram_basis(special_solutions(A'))))
```

```text
singular values [8.3666 0.0000], rank 1
row space [0.4472 0.8944], null space [0.8944 -0.4472]
column space [0.2673 0.5345 0.8018]
left null space:
[ -0.8944  -0.3586 ]
[  0.4472  -0.7171 ]
[       0   0.5976 ]
```

## Check

```matlab
check(r == 1 && abs(S(1) - sqrt(70)) < 1e-9, 'rank 1, sqrt 70')
check(norm(A * v2) < 1e-9, 'null space')
left = gram_basis(special_solutions(A'));
check(abs(dot(u1, left(:, 1))) < 1e-9 && abs(dot(u1, left(:, 2))) < 1e-9, 'perpendicular to the column space')
disp('four subspaces')
```

```text
four subspaces
```

### Answer

Row space $(1,2)/\sqrt5$, null space $(2,-1)/\sqrt5$, column space $(1,2,3)/\sqrt{14}$, and two unit vectors at right angles to it.

## Limits

Numerical rank depends on where "zero" is drawn.

## Exercises

1. Why $\sigma_1 = \sqrt{70}$?
2. Dimension of the left null space of a $5\times3$ of rank 2?

### Solutions

1. $|(1,2,3)|\cdot|(1,2)| = \sqrt{14}\sqrt5$.
2. 3.

## Summary

- The SVD hands out orthonormal bases for all four subspaces.
