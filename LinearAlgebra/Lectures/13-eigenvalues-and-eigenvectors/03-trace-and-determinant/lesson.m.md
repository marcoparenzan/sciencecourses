# 13.3 Trace and determinant

**Question.** A $2\times2$ matrix has trace 6 and determinant 8. What are its eigenvalues?

**You need:** 13.2. **You get:** two quick checks, and a map of all $2\times2$ behaviour.

## The picture

The sign of $(\mathrm{tr})^2 - 4\det$ separates real from complex eigenvalues.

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
tr = linspace(-7, 7, 141);
figure('Position', [100 100 700 500])
plot(tr, tr.^2 / 4, 'Color', '#2a78d6', 'LineWidth', 2, 'DisplayName', 'det = tr²/4'), hold on
plot(6, 8, 'o', 'Color', '#000000', 'MarkerSize', 8, 'DisplayName', 'the matrix of the question')
text(-2, 9, 'complex pair'), text(0.5, -3, 'real, opposite signs')
xlabel('trace'), ylabel('determinant'), grid on, legend('Location', 'southwest'), ylim([-5 12])
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

Comparing coefficients in $\prod(\lambda - \lambda_k)$ with $\det(\lambda I - A)$:

$$\operatorname{tr}A = \sum_k \lambda_k, \qquad \det A = \prod_k \lambda_k \tag{1}$$

For $2\times2$, $\lambda = \tfrac12\left(\mathrm{tr} \pm \sqrt{\mathrm{tr}^2 - 4\det}\right)$.

## Compute

```matlab
fprintf('from trace and determinant: %s\n', cx(roots([1 -6 8])))
A = [3 1; 1 3];
fprintf('one such matrix: trace %d, det %s, eigenvalues %s\n', trace(A), num(det(A)), cx(eig_sorted(A)))
```

```text
from trace and determinant: [4  2]
one such matrix: trace 6, det 8, eigenvalues [4  2]
```

## Check

```matlab
rng(2)
B = randn(4);
w = eig_sorted(B);
check(abs(sum(w) - trace(B)) < 1e-9, 'sum is the trace')
check(abs(prod(w) - det(B)) < 1e-9, 'product is the determinant')
wa = eig_sorted(A);
check(abs(real(wa(1)) - 4) < 1e-9 && abs(real(wa(2)) - 2) < 1e-9, '4 and 2')
disp('verified on a random 4x4 as well')
```

```text
verified on a random 4x4 as well
```

### Answer

4 and 2.

## Limits

Trace and determinant do not fix the matrix, nor its eigenvectors. For $n > 2$ they do not even fix the eigenvalues.

## Exercises

1. Eigenvalues with trace 0 and determinant 1?
2. One eigenvalue of a $2\times2$ is 3, the trace is 1: the other?

### Solutions

1. $\pm i$.
2. $-2$.

## Summary

- Trace is the sum, determinant the product of the eigenvalues.
