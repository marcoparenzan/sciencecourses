# 25.4 The Schmidt decomposition is an SVD

**Question.** How entangled is $\cos\theta|00\rangle + \sin\theta|11\rangle$, and any other two-qubit state?

**You need:** 25.3, 17.3. **You get:** a number for entanglement.

## The picture

```matlab
% Helpers of this lesson
function check(condition, what)
  if ~condition, error('check failed: %s', what); end
end

% A number with at most this many decimals.
function s = num(x, digits)
  if nargin < 2, digits = 4; end
  s = sprintf('%.*f', digits, x * (1 + 4 * eps));     % ties go away from zero, as in the C# lessons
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

% Thin SVD with a fixed choice of signs: the largest component of each left singular vector is positive.
function [U, s, V] = svd_signed(A)
  [U, D, V] = svd(A, 'econ');
  s = diag(D)';
  for j = 1:numel(s)
    sizes = abs(U(:, j));
    lead = find(sizes >= max(sizes) - 1e-9, 1);
    if U(lead, j) < 0
      U(:, j) = -U(:, j);
      V(:, j) = -V(:, j);
    end
  end
end
```

```matlab
function h = entropy_bits(p)
  p = p(p > 1e-15);
  h = -sum(p .* log2(p));
end

th = linspace(0, 90, 91);
bits = zeros(size(th));
for k = 1:numel(th), bits(k) = entropy_bits([cosd(th(k)) ^ 2, sind(th(k)) ^ 2]); end
figure('Position', [100 100 800 450])
plot(th, bits, 'Color', '#2a78d6', 'LineWidth', 2), xlabel('θ, degrees'), ylabel('entanglement, bits')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

The SVD of the amplitude table $C = U\Sigma V^\dagger$ gives

$$|\psi\rangle = \sum_k \sigma_k |u_k\rangle|v_k\rangle, \qquad \sum\sigma_k^2 = 1 \tag{1}$$

The entropy $S = -\sum \sigma_k^2\log_2\sigma_k^2$ is 0 for products and 1 bit for a Bell state.

## Compute

```matlab
C = [0.5 0.5; 0.5 -0.1];
C = C / sqrt(sum(sum(C .* C)));
sigma = svd(C);
fprintf('Schmidt coefficients %s\n', show(sigma, 4))
fprintf('entanglement %s bits\n', num(entropy_bits(sigma .^ 2)))
```

```text
Schmidt coefficients [0.8983 0.4394]
entanglement 0.7079 bits
```

## Check

```matlab
check(abs(sum(sigma .^ 2) - 1) < 1e-12, 'normalised')
[U, S, V] = svd_signed(C);
rebuilt = zeros(2, 2);
for k = 1:2, rebuilt = rebuilt + S(k) * U(:, k) * V(:, k)'; end
check(max(max(abs(rebuilt - C))) < 1e-12, 'decomposition')
disp('singular values measure entanglement')
```

```text
singular values measure entanglement
```

### Answer

The singular values of the table tell: here $H(\cos^2\theta)$ bits, at most 1.

## Limits

The library `Svd` is for real tables; for complex ones take the eigenvalues of $CC^\dagger$.

## Exercises

1. Schmidt coefficients of a Bell state?
2. Largest number of terms for a qubit and a qutrit?

### Solutions

1. $1/\sqrt2$ twice.
2. Two.

## Summary

- Any two-part state is a short sum of paired orthogonal states.
