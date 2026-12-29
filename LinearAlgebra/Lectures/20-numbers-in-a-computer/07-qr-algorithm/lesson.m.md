# 20.7 The QR algorithm for eigenvalues

**Question.** How are all the eigenvalues of a matrix actually computed?

**You need:** 10.4, 14.7. **You get:** the workhorse behind `Eig`.

## The picture

The entries below the diagonal shrink step by step.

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
```

```matlab
function [q, r] = qr_steps(M)
  n = size(M, 1);
  q = zeros(n, n);
  r = zeros(n, n);
  for j = 1:n
    v = M(:, j);
    for i = 1:j - 1
      r(i, j) = dot(q(:, i), v);
      v = v - r(i, j) * q(:, i);
    end
    r(j, j) = norm(v);
    q(:, j) = v / r(j, j);
  end
end

A = [4 1 1; 1 3 1; 1 1 1];
T = A;
below = zeros(1, 30);
for k = 1:30
  [Q, R] = qr_steps(T);
  T = R * Q;
  below(k) = max([abs(T(2, 1)) abs(T(3, 1)) abs(T(3, 2))]);
end
figure('Position', [100 100 800 450])
semilogy(1:30, below, 'o-', 'Color', '#2a78d6', 'DisplayName', 'largest entry below the diagonal')
xlabel('step'), legend('Location', 'northeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$A_k = Q_kR_k, \qquad A_{k+1} = R_kQ_k = Q_k^\mathsf{T}A_kQ_k \tag{1}$$

Every $A_k$ is similar to $A$, and they tend to triangular (Schur) form. Real codes add shifts and first reduce to nearly triangular shape.

## Compute

```matlab
diagonal = diag(T);
values = eig_sorted(A);
fprintf('diagonal after 30 steps %s\n', show(diagonal, 6))
fprintf('Eig                     %s\n', cx(values, 6))
```

```text
diagonal after 30 steps [5.08613 2.428007 0.485863]
Eig                     [5.08613  2.428007  0.485863]
```

## Check

```matlab
check(max(abs(diagonal - real(values(:)))) < 1e-6, 'eigenvalues on the diagonal')
check(below(end) < 1e-6, 'triangular')
disp('similarity steps reveal the spectrum')
```

```text
similarity steps reveal the spectrum
```

### Answer

By factoring $A = QR$, multiplying back as $RQ$, and repeating.

## Limits

Without shifts, convergence is slow when two eigenvalues have nearly the same size.

## Exercises

1. Why does (1) keep the eigenvalues?
2. Why no finite algorithm in general?

### Solutions

1. It is a similarity.
2. It would solve polynomials of degree 5 and more by formulae.

## Summary

- Eigenvalues are found by iteration, never by the polynomial.
