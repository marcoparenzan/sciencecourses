# 22.3 Principal components

**Question.** Four measurements per item: how many numbers really vary?

**You need:** 22.2, 17.5. **You get:** dimension reduction.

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
rng(17)
data = zeros(150, 4);
for i = 1:150
  a = randn(); b = randn();
  data(i, 1) = 2 * a + 0.1 * randn();
  data(i, 2) = a + b + 0.1 * randn();
  data(i, 3) = -a + 2 * b + 0.1 * randn();
  data(i, 4) = b + 0.1 * randn();
end
X = data - mean(data);
[U, S, V] = svd_signed(X);
share = S .^ 2 / sum(S .^ 2);
figure('Position', [100 100 1000 450])
subplot(1, 2, 1), bar(1:4, share, 'FaceColor', '#2a78d6', 'EdgeColor', 'none'), title('share of variance')
subplot(1, 2, 2), plot(S(1) * U(:, 1), S(2) * U(:, 2), 'o', 'Color', '#8c8c8c', 'MarkerSize', 3), axis equal, title('first two components')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$X = U\Sigma V^\mathsf{T}$: the columns of $U\Sigma$ are the coordinates of the items in the principal directions, and keeping $k$ of them loses a share

$$\frac{\sigma_{k+1}^2 + \cdots}{\sigma_1^2 + \cdots} \tag{1}$$

## Compute

```matlab
fprintf('shares %s\n', show(share, 4))
fprintf('two components keep %s\n', num(share(1) + share(2)))
```

```text
shares [0.6246 0.3738 0.0008 0.0008]
two components keep 0.9984
```

## Check

```matlab
check(share(1) + share(2) > 0.98 && share(3) < 0.01, 'two directions carry it')
disp('four measurements, two quantities')
```

```text
four measurements, two quantities
```

### Answer

Two: the data were built from two hidden numbers plus small noise.

## Limits

Deciding "how many" needs a judgement about noise; components need not have a meaning.

## Exercises

1. What if one variable is multiplied by 1000?
2. Are the component scores correlated?

### Solutions

1. It dominates the first component.
2. No.

## Summary

- Few directions often explain most of the variation.
