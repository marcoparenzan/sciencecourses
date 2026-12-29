# 18.5 Normal matrices and the spectral theorem

**Question.** Which matrices have an orthonormal basis of eigenvectors?

**You need:** 18.3, 18.4. **You get:** the general spectral theorem.

## The picture

Hermitian eigenvalues lie on the real line, unitary on the circle, normal ones anywhere.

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

function circle(radius, centre, color, width)
  if nargin < 1, radius = 1; end
  if nargin < 2, centre = [0 0]; end
  if nargin < 3, color = '#8c8c8c'; end
  if nargin < 4, width = 1; end
  t = linspace(0, 2 * pi, 241);
  plot(centre(1) + radius * cos(t), centre(2) + radius * sin(t), 'Color', color, 'LineWidth', width); hold on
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
N = [1i, -1; 1, 1i];
figure('Position', [100 100 600 600])
circle()
for z = eig_sorted([2, -1i; 1i, 2]).', plot(real(z), imag(z), 'o', 'Color', '#2a78d6', 'MarkerSize', 9), hold on, end
for z = eig_sorted(N).', plot(real(z), imag(z), 'o', 'Color', '#eb6834', 'MarkerSize', 9), end
text(1.1, 0.15, 'Hermitian: real'), text(0.1, 2.1, 'a normal one')
axis equal, xlim([-1.5 3.5]), ylim([-1.5 2.5]), grid on
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$A = U\Lambda U^\dagger \text{ with unitary } U \iff A^\dagger A = AA^\dagger \tag{1}$$

Such $A$ is **normal**: Hermitian, anti-Hermitian and unitary matrices are cases.

## Compute

```matlab
[w, V] = eig_sorted(N);
fprintf('eigenvalues of N %s\n', cx(w))
fprintf('V† V =\n%s\n', showmc(V' * V))
gap = @(M) max(max(abs(M' * M - M * M')));
shear = [1 1; 0 1];
fprintf('commutator of N: %s, of a shear: %s\n', num(gap(N), 2), num(gap(shear), 2))
```

```text
eigenvalues of N [2i  0]
V† V =
[ 1  0 ]
[ 0  1 ]
commutator of N: 0, of a shear: 1
```

## Check

```matlab
check(gap(N) < 1e-12 && gap(shear) > 0.5, 'normal and not')
check(max(max(abs(V' * V - eye(2)))) < 1e-9, 'orthonormal eigenvectors')
disp('normal matrices diagonalise unitarily')
```

```text
normal matrices diagonalise unitarily
```

### Answer

The normal ones, $A^\dagger A = AA^\dagger$.

## Limits

A matrix can be diagonalisable without being normal: the basis is then skew.

## Exercises

1. Is a shear normal?
2. A normal matrix with all eigenvalues real is?

### Solutions

1. No.
2. Hermitian.

## Summary

- Normal = orthonormal eigenbasis.
