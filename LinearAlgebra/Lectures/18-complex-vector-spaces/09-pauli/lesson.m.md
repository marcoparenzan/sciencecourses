# 18.9 The Pauli matrices

**Question.** Can every $2\times2$ Hermitian matrix be built from four fixed ones?

**You need:** 18.3, 6.5. **You get:** the basis of the qubit.

## The picture

$H = aI + xX + yY + zZ$ has eigenvalues $a \pm |(x,y,z)|$: the traceless part is an arrow in space.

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

% A complex number as a+bi, or a list of them, with at most this many decimals.
function s = cx(z, digits)
  if nargin < 2, digits = 4; end
  if numel(z) > 1
    s = '[';
    for k = 1:numel(z)
      if k > 1, s = [s '  ']; end
      s = [s cx(z(k), digits)];
    end
    s = [s ']'];
    return
  end
  re = num(real(z), digits); im = num(imag(z), digits);
  if strcmp(im, '0'), s = re; return, end
  if strcmp(im, '1'), unit = 'i'; elseif strcmp(im, '-1'), unit = '-i'; else, unit = [im 'i']; end
  if strcmp(re, '0'), s = unit; elseif unit(1) == '-', s = [re unit]; else, s = [re '+' unit]; end
end

% Eigenvalues (largest real part first) and unit eigenvectors, the largest component of each real and positive.
function [w, v] = eig_sorted(A)
  [V, D] = eig(A);
  w = diag(D);
  [~, order] = sortrows([-round(real(w) * 1e9) / 1e9, -imag(w)]);
  w = w(order); v = V(:, order);
  for j = 1:size(v, 2)
    magnitude = abs(v(:, j));
    k = find(magnitude >= max(magnitude) - 1e-9, 1);
    v(:, j) = v(:, j) * (conj(v(k, j)) / abs(v(k, j)));
  end
end

% A complex matrix, one row per line, with the columns aligned.
function s = showmc(A, digits)
  if nargin < 2, digits = 4; end
  width = zeros(1, size(A, 2));
  for i = 1:size(A, 1)
    for j = 1:size(A, 2), width(j) = max(width(j), length(cx(A(i, j), digits))); end
  end
  s = '';
  for i = 1:size(A, 1)
    if i > 1, s = [s sprintf('\n')]; end
    s = [s '['];
    for j = 1:size(A, 2)
      t = cx(A(i, j), digits);
      s = [s ' ' repmat(' ', 1, width(j) - length(t) + (j > 1)) t];
    end
    s = [s ' ]'];
  end
end
```

```matlab
figure('Position', [100 100 700 600])
space(1.2, 25, -50)
arrow3([1 0 0], '#2a78d6', 'X'), arrow3([0 1 0], '#eb6834', 'Y'), arrow3([0 0 1], '#1b9e5a', 'Z')
arrow3([0.6 0 0.8], '#000000', '0.6 X + 0.8 Z')
legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$X = \begin{bmatrix}0&1\\1&0\end{bmatrix},\ Y = \begin{bmatrix}0&-i\\i&0\end{bmatrix},\ Z = \begin{bmatrix}1&0\\0&-1\end{bmatrix} \tag{1}$$

$$X^2 = Y^2 = Z^2 = I, \qquad XY = iZ = -YX \tag{2}$$

## Compute

```matlab
X = [0 1; 1 0];
Y = [0, -1i; 1i, 0];
Z = [1 0; 0 -1];
fprintf('XY =\n%s\n', showmc(X * Y))
H = 0.6 * X + 0.8 * Z;
fprintf('eigenvalues of 0.6 X + 0.8 Z: %s\n', show(real(eig_sorted(H)), 4))
```

```text
XY =
[ i   0 ]
[ 0  -i ]
eigenvalues of 0.6 X + 0.8 Z: [1 -1]
```

## Check

```matlab
same = @(p, q) max(max(abs(p - q))) < 1e-12;
one = eye(2);
check(same(X * X, one) && same(Y * Y, one) && same(Z * Z, one), 'squares')
check(same(X * Y, 1i * Z) && same(Y * X, -1i * Z), 'XY = iZ')
G = [3, 1-2i; 1+2i, -1];
parts = [trace(one * G) trace(X * G) trace(Y * G) trace(Z * G)] / 2;
rebuilt = parts(1) * one + parts(2) * X + parts(3) * Y + parts(4) * Z;
check(same(rebuilt, G) && all(abs(imag(parts)) < 1e-12), 'real coefficients rebuild H')
disp('a basis of four')
```

```text
a basis of four
```

### Answer

Yes: $I, X, Y, Z$, with real coefficients $\tfrac12\operatorname{tr}(PH)$.

## Limits

This basis is for dimension 2; $n$ qubits use their tensor products (25.2).

## Exercises

1. Eigenvectors of $Z$?
2. $\operatorname{tr}X$, $\det X$?

### Solutions

1. $(1,0)$ and $(0,1)$.
2. 0 and $-1$.

## Summary

- A Hermitian $2\times2$ is a number plus an arrow in space.
