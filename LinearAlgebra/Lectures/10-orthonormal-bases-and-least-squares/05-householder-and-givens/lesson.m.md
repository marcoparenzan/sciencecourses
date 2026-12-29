# 10.5 Householder reflections and Givens rotations

**Question.** Gram-Schmidt is exact on paper. Why do libraries not use it as written?

**You need:** 9.6, 10.4. **You get:** QR by rigid movements, and a failure to remember.

## The picture

A Givens rotation turns a column until one component vanishes:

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

% A number as 1.23E-4, with at most two decimals.
function s = sci(x)
  parts = strsplit(sprintf('%.2E', x), 'E');
  s = sprintf('%sE%+d', regexprep(parts{1}, '\.?0+$', ''), str2double(parts{2}));
end
```

```matlab
v = [3; 4];
r = norm(v);
G = [v(1)/r v(2)/r; -v(2)/r v(1)/r];
figure
arrow(v, '#2a78d6', 'v'), arrow(G * v, '#eb6834', 'G v')
t = linspace(0, pi / 2, 60);
plot(5 * cos(t), 5 * sin(t), '--', 'Color', '#8c8c8c', 'LineWidth', 1)
grid on, axis equal, xlim([-1 6]), ylim([-1 5]), legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

**Givens:** a rotation in one coordinate plane zeroes one entry. **Householder:** a mirror (9.6) zeroes a whole column below the diagonal. Both are orthogonal, so errors are not magnified.

$$G = \frac1r\begin{bmatrix}a&b\\-b&a\end{bmatrix},\quad r=\sqrt{a^2+b^2}, \qquad G\begin{bmatrix}a\\b\end{bmatrix}=\begin{bmatrix}r\\0\end{bmatrix} \tag{1}$$

## Compute

Nearly parallel columns break plain Gram-Schmidt:

```matlab
tiny = 1e-8;
columns = [1 1 1; tiny 0 0; 0 tiny 0; 0 0 tiny];
q = zeros(4, 3);
for k = 1:3
  a = columns(:, k);
  w = a;
  for j = 1:k-1, w = w - dot(q(:, j), a) * q(:, j); end
  q(:, k) = w / norm(w);
end
fprintf('classical Gram-Schmidt: q2.q3 = %s\n', num(dot(q(:, 2), q(:, 3))))
safe = gram_basis(columns);
fprintf('Orth, two passes:       q2.q3 = %s\n', sci(dot(safe(:, 2), safe(:, 3))))
```

```text
classical Gram-Schmidt: q2.q3 = 0.5
Orth, two passes:       q2.q3 = 0E+0
```

## Check

```matlab
fprintf('G v = %s\n', show(G * v, 4))
check(norm(G * v - [5; 0]) < 1e-12, '(5, 0)')
check(abs(dot(q(:, 2), q(:, 3)) - 0.5) < 1e-6 && abs(dot(safe(:, 2), safe(:, 3))) < 1e-12, 'lost and kept')
```

```text
G v = [5 0]
```

### Answer

In floating point it can lose orthogonality completely: here two "orthogonal" vectors make an angle of $60°$.

## Limits

Gram-Schmidt done in modified form, or twice, is good enough for many uses. Householder is the standard for dense matrices.

## Exercises

1. How many Givens rotations make a 3×3 matrix triangular?
2. Why are orthogonal steps safe?

### Solutions

1. Three.
2. They do not change lengths, so errors do not grow.

## Summary

- QR in practice: mirrors or rotations.
- Exact algebra and floating point are not the same.
