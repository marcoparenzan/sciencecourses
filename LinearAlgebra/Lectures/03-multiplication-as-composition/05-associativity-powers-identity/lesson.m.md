# 3.5 Associativity, powers, and the identity

**Question.** A wheel turns by $45°$ at each step. Where are the spokes after 10 steps?

**You need:** 3.1. **You get:** brackets that do not matter, powers of a matrix, and the matrix that does nothing.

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
```

```matlab
R = [cos(pi/4) -sin(pi/4); sin(pi/4) cos(pi/4)];
function result = power_of(M, n)
  result = eye(size(M, 1));
  for i = 1:n, result = M * result; end
end

figure
for n = 0:7
  v = power_of(R, n) * [1; 0];
  if n == 0, color = '#2a78d6'; elseif n == 2, color = '#eb6834'; else, color = '#8c8c8c'; end
  arrow(v, color)
  plot(1.15 * v(1), 1.15 * v(2), 'o', 'Color', '#000000', 'MarkerSize', 3)
end
axis equal, xlim([-1.5 1.5]), ylim([-1.5 1.5]), title('the powers of R applied to (1, 0)')
```

![Figure 1](lesson.m_images/cell-003-1.png)

Blue: the start, $R^0$. Orange: $R^2$, a quarter turn. $R^8$ brings the start back.

## Equations

Composition does not care about brackets:

$$(AB)C = A(BC) \tag{1}$$

because both mean: first $C$, then $B$, then $A$. So $A^n = A A \cdots A$ is well defined, and $A^m A^n = A^{m+n}$. The **identity** $I$ moves nothing:

$$AI = IA = A, \qquad A^0 = I \tag{2}$$

## Compute

```matlab
fprintf('R^8 =\n%s\n', showm(power_of(R, 8)))
fprintf('R^10 =\n%s\n', showm(power_of(R, 10)))
```

```text
R^8 =
[ 1  0 ]
[ 0  1 ]
R^10 =
[ 0  -1 ]
[ 1   0 ]
```

The brackets change the cost, not the result. For $ABv$, computing $A(Bv)$ is much cheaper than $(AB)v$:

```matlab
n = 1000;
fprintf('(A B) v: %d multiplications\n', n^3 + n^2)
fprintf('A (B v): %d multiplications\n', 2 * n^2)
```

```text
(A B) v: 1001000000 multiplications
A (B v): 2000000 multiplications
```

## Check

```matlab
R2 = power_of(R, 2);
difference = power_of(R, 10) - R2;
check(max(abs(difference(:))) < 1e-12, 'R^10 = R^2')
fprintf('%s\n', showm(R2))
```

```text
[ 0  -1 ]
[ 1   0 ]
```

### Answer

As after 2 steps: $R^{10} = R^8 R^2 = R^2$, a quarter turn.

## Limits

Associative is not commutative: brackets may move, factors may not. Large powers are better computed with eigenvalues (14.2).

## Exercises

1. What is $S^{100}$ for the shear $\begin{bmatrix}1&1\\0&1\end{bmatrix}$?
2. What is $P^{100}$ for a projection?

### Solutions

1. $\begin{bmatrix}1&100\\0&1\end{bmatrix}$.
2. $P$.

## Summary

- Brackets are free, order is not.
- $A^n$ is the movement done $n$ times.
- $I$ is the movement that does nothing.
