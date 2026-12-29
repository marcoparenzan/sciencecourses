# 18.3 Hermitian matrices

**Question.** What are the eigenvalues of $\begin{bmatrix}2&-i\\i&2\end{bmatrix}$?

**You need:** 18.2, 16.1. **You get:** complex matrices with real spectrum.

## The picture

The value $\langle v, Hv\rangle$ is real for every $v$. Over states $v = (\cos\frac\theta2, i\sin\frac\theta2)$:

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
H = [2, -1i; 1i, 2];
th = linspace(0, 360, 361);
values = zeros(size(th));
for k = 1:numel(th)
  v = [cosd(th(k) / 2); 1i * sind(th(k) / 2)];
  values(k) = real(v' * H * v);
end
figure('Position', [100 100 800 400])
plot(th, values, 'Color', '#2a78d6', 'LineWidth', 2), xlabel('θ, degrees'), ylabel('<v, H v>')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$H$ is **Hermitian** when $H^\dagger = H$. Then $\langle v, Hv\rangle$ is real, the eigenvalues are real, and eigenvectors of different eigenvalues are orthogonal: the proofs of 16.1 with $\dagger$ for $\mathsf T$.

## Compute

```matlab
[w, V] = eig_sorted(H);
w = real(w);
fprintf('eigenvalues %s\n', show(w, 4))
fprintf('eigenvectors =\n%s\n', showmc(V))
```

```text
eigenvalues [3 1]
eigenvectors =
[  0.7071    0.7071 ]
[ 0.7071i  -0.7071i ]
```

## Check

```matlab
check(abs(w(1) - 3) < 1e-9 && abs(w(2) - 1) < 1e-9, '3 and 1')
check(abs(V(:, 1)' * V(:, 2)) < 1e-9, 'orthogonal')
check(abs(max(values) - 3) < 1e-9 && abs(min(values) - 1) < 1e-9, 'range of the quotient')
disp('3 and 1')
```

```text
3 and 1
```

### Answer

3 and 1.

## Limits

Symmetric with complex entries is not Hermitian and need not have real eigenvalues.

## Exercises

1. Diagonal of a Hermitian matrix?
2. Is $iH$ Hermitian?

### Solutions

1. Real.
2. No: it is anti-Hermitian.

## Summary

- Hermitian: real eigenvalues, orthonormal eigenvectors. These are the observables of quantum mechanics.
