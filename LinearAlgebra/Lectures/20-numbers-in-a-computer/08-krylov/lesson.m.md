# 20.8 Krylov subspaces

**Question.** How much of a huge matrix can be learnt from $b, Ab, A^2b, \dots$?

**You need:** 13.8, 10.3. **You get:** the idea behind large-scale methods.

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
```

```matlab
n = 200;
d = zeros(n, 1);
for k = 0:n - 1
  if k < 197, d(k + 1) = 1 + 4 * k / 196; else, d(k + 1) = 8 + (k - 196) * 2; end   % a diagonal matrix with three outliers
end
A = diag(d);
q = ones(n, 1) / sqrt(n);
estimates = cell(1, 20);
for k = 1:20
  v = A * q(:, end);
  for again = 1:2
    for j = 1:size(q, 2)
      v = v - dot(q(:, j), v) * q(:, j);
    end
  end
  estimates{k} = sort(eig(q' * A * q), 'descend');
  q(:, end + 1) = v / norm(v);
end
figure('Position', [100 100 800 450])
for k = 1:20
  plot(k * ones(size(estimates{k})), estimates{k}, 'o', 'Color', '#2a78d6', 'MarkerSize', 3), hold on
end
xlabel('size of the Krylov space'), ylabel('eigenvalue estimates')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$\mathcal{K}_k = \mathrm{span}(b, Ab, \dots, A^{k-1}b) \tag{1}$$

With an orthonormal basis $Q_k$, the small matrix $Q_k^\mathsf{T}AQ_k$ approximates $A$; the outer eigenvalues appear first (Lanczos, Arnoldi).

## Compute

```matlab
largest = [d(n) d(n - 1) d(n - 2)];
top = estimates{end}(1:3);
fprintf('true largest:      %s\n', show(largest, 4))
fprintf('from 20 vectors:   %s\n', show(top, 4))
```

```text
true largest:      [14 12 10]
from 20 vectors:   [14 12 10]
```

## Check

```matlab
check(max(abs(top(:)' - largest)) < 1e-6, 'three largest')
disp('20 multiplications instead of a 200 x 200 problem')
```

```text
20 multiplications instead of a 200 x 200 problem
```

### Answer

A lot about the extreme eigenvalues and about solutions of systems, with a few dozen multiplications.

## Limits

Eigenvalues inside a dense cluster converge slowly; the basis must be kept orthogonal.

## Exercises

1. Dimension of $\mathcal{K}_k$ if $b$ is an eigenvector?
2. Which method of 20 lives in Krylov spaces?

### Solutions

1. 1.
2. Conjugate gradients.

## Summary

- Repeated multiplication explores the directions that matter.
