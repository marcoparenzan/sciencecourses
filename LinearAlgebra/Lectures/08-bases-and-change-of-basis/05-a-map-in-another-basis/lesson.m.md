# 8.5 A linear map in another basis: B⁻¹AB

**Question.** The mirror on the line through $(2, 1)$ has the matrix $\begin{bmatrix}0.6&0.8\\0.8&-0.6\end{bmatrix}$. In which basis does it become simple?

**You need:** 2.3, 8.2. **You get:** how the matrix of a map changes when the basis changes.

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
A = [0.6 0.8; 0.8 -0.6];
B = [2 -1; 1 2];

figure
plot([-3 4], [-1.5 2], '--', 'Color', '#000000', 'LineWidth', 1, 'DisplayName', 'mirror'), hold on
arrow(B(:, 1), '#2a78d6', 'b1, on the mirror')
arrow(B(:, 2), '#eb6834', 'b2, across it')
arrow(A * B(:, 2), '#1b9e5a', 'image of b2')
axis equal, grid on, xlim([-3 4]), ylim([-3 3]), legend('Location', 'southeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

In the basis made of one arrow along the mirror and one across it, the movement is: keep the first, reverse the second.

## Equations

To apply the map to coordinates in $B$: translate to the standard basis, move, translate back.

$$M = B^{-1} A B \tag{1}$$

Read right to left: $B$ then $A$ then $B^{-1}$. Column $j$ of $M$ is $A b_j$ written in the basis $B$.

## Compute

```matlab
M = inv(B) * (A * B);
fprintf('B^-1 A B =\n%s\n', showm(M))
```

```text
B^-1 A B =
[ 1   0 ]
[ 0  -1 ]
```

## Check

Follow one arrow by both roads:

```matlab
coordinates = [1.5; -2];
road1 = A * (B * coordinates);
road2 = B * (M * coordinates);
fprintf('%s and %s\n', show(road1, 4), show(road2, 4))
check(norm(road1 - road2) < 1e-12, 'same arrow')
check(max(max(abs(M - diag([1 -1])))) < 1e-12, 'diag(1, -1)')
```

```text
[1 5.5] and [1 5.5]
```

### Answer

In the basis $(2,1)$, $(-1,2)$ the mirror is $\begin{bmatrix}1&0\\0&-1\end{bmatrix}$.

## Limits

Not every map has a basis in which it is diagonal: a shear has none (14.5).

## Exercises

1. What is the matrix of the identity in any basis?
2. In the same basis, what is the projection onto the mirror line?

### Solutions

1. $I$.
2. $\operatorname{diag}(1, 0)$.

## Summary

- Same map, new basis: $B^{-1}AB$.
- A good basis turns a full matrix into a diagonal one.
