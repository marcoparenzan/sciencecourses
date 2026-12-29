# 14.7 Schur's triangular form

**Question.** Can every matrix be made triangular by a rotation of the basis?

**You need:** 13.2, 10.2. **You get:** the stable cousin of the Jordan form.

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

function circle(radius, centre, color, width)
  if nargin < 1, radius = 1; end
  if nargin < 2, centre = [0 0]; end
  if nargin < 3, color = '#8c8c8c'; end
  if nargin < 4, width = 1; end
  t = linspace(0, 2 * pi, 241);
  plot(centre(1) + radius * cos(t), centre(2) + radius * sin(t), 'Color', color, 'LineWidth', width); hold on
end
```

```matlab
A = [5 -1; 4 1];
q1 = [1; 2] / sqrt(5); q2 = [-2; 1] / sqrt(5);
figure('Position', [100 100 600 600])
arrow(q1, '#2a78d6', 'q1, an eigenvector'), arrow(q2, '#eb6834', 'q2, at right angles')
arrow((A * q2) / 3, '#1b9e5a', 'A q2 / 3')
circle()
axis equal, xlim([-2.5 2]), ylim([-1.5 2]), legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

For every square $A$ there are a unitary $Q$ (orthogonal if the eigenvalues are real) and an upper triangular $T$ with

$$A = QTQ^\mathsf{T} \tag{1}$$

Proof by induction: take one unit eigenvector as $q_1$, complete it to an orthonormal basis, repeat on the rest. The diagonal of $T$ holds the eigenvalues.

## Compute

```matlab
Q = [q1 q2];
T = Q' * A * Q;
fprintf('T =\n%s\n', showm(T))
```

```text
T =
[ 3  -5 ]
[ 0   3 ]
```

## Check

```matlab
check(abs(T(2, 1)) < 1e-12 && abs(T(1, 1) - 3) < 1e-12 && abs(T(2, 2) - 3) < 1e-12 && abs(T(1, 2) + 5) < 1e-12, 'triangular')
disp('triangular in an orthonormal basis')
```

```text
triangular in an orthonormal basis
```

### Answer

Yes, over the complex numbers. Here $T = \begin{bmatrix}3&-5\\0&3\end{bmatrix}$.

## Limits

$T$ is not unique, and it is not diagonal even when $A$ can be diagonalised by a skew basis.

## Exercises

1. What is $T$ for a symmetric $A$?
2. $\det A$ from $T$?

### Solutions

1. Diagonal (16.2).
2. The product of its diagonal.

## Summary

- An orthonormal basis always reaches triangular form.
