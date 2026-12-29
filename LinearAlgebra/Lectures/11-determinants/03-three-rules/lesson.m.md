# 11.3 Three rules that fix the determinant

**Question.** Where does $ad - bc$ come from?

**You need:** 11.1, 11.2. **You get:** the determinant from three properties.

## The picture

Linearity in one column: parallelograms with a common side add their areas.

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
```

```matlab
a = [3 0]; b = [1 1.5]; c = [0.5 1];
figure
fill([0 a(1) a(1)+b(1) b(1)], [0 a(2) a(2)+b(2) b(2)], '#2a78d6', 'FaceAlpha', 0.3, 'DisplayName', 'on a, b'), hold on
fill([b(1) a(1)+b(1) a(1)+b(1)+c(1) b(1)+c(1)], [b(2) b(2) b(2)+c(2) b(2)+c(2)], '#eb6834', 'FaceAlpha', 0.3, 'DisplayName', 'on a, c, stacked')
arrow(a, '#000000'), arrow(b, '#2a78d6'), arrow(c, '#eb6834', '', b)
arrow(b + c, '#1b9e5a', 'b + c')
axis equal, grid on, legend('Location', 'northwest'), xlim([-1 6]), ylim([-0.5 4])
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

1. $\det I = 1$.
2. Exchanging two rows changes the sign.
3. It is linear in each row separately.

From these, $(a, b) = a\,e_1 + b\,e_2$ and $(c,d) = c\,e_1 + d\,e_2$ expand into four terms; those with a repeated row vanish (by rule 2), and

$$\det = ad\cdot\det I + bc\cdot\det\begin{bmatrix}0&1\\1&0\end{bmatrix} = ad - bc \tag{1}$$

## Compute

```matlab
D = @(u, v) u(1) * v(2) - u(2) * v(1);
total = b + c;
fprintf('D(a, b) = %s, D(a, c) = %s, D(a, b + c) = %s\n', num(D(a, b)), num(D(a, c)), num(D(a, total)))
fprintf('D(a, a) = %s\n', num(D(a, a)))
```

```text
D(a, b) = 4.5, D(a, c) = 3, D(a, b + c) = 7.5
D(a, a) = 0
```

## Check

```matlab
check(D(a, total) == D(a, b) + D(a, c) && D(a, a) == 0 && D([1 0], [0 1]) == 1, 'the three rules')
disp('rules hold')
```

```text
rules hold
```

### Answer

It is the only function of the rows with the three properties.

## Limits

Linear in **each row**, not in the matrix: $\det(A+B) \ne \det A + \det B$, and $\det(2A) = 2^n\det A$.

## Exercises

1. Why is the determinant zero with two equal rows?
2. Does adding a multiple of one row to another change it?

### Solutions

1. Exchanging them changes the sign and nothing else.
2. No: by linearity the extra term has two equal rows.

## Summary

- Normalised, alternating, linear in each row.
