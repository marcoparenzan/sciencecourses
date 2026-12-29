# 17.3 A = UΣVᵀ: rotate, stretch, rotate

**Question.** Can any $2\times2$ matrix be done as two turns (or mirrors) and one stretch?

**You need:** 17.2, 3.1. **You get:** the decomposition as three movements.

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
A = [1 1; 0 1];
[U, S, V] = svd_signed(A);
D = diag(S);
names = {'start', 'V^T', 'Σ V^T', 'U Σ V^T'};
steps = {eye(2), V', D * V', U * D * V'};
t = linspace(0, 2 * pi, 200);
figure('Position', [100 100 1200 350])
for k = 1:4
  subplot(1, 4, k)
  M = steps{k};
  image_of = M * [cos(t); sin(t)];
  plot(image_of(1, :), image_of(2, :), 'Color', '#8c8c8c'), hold on
  arrow(M(:, 1), '#2a78d6'), arrow(M(:, 2), '#eb6834')
  axis equal, xlim([-1.8 1.8]), ylim([-1.8 1.8]), title(names{k})
end
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

For any $m \times n$ matrix

$$A = U\Sigma V^\mathsf{T} = \sum_k \sigma_k u_k v_k^\mathsf{T} \tag{1}$$

with $U$, $V$ orthogonal and $\Sigma$ diagonal, not negative.

## Compute

```matlab
fprintf('stretches %s\n', show(S))
fprintf('det U = %.0f, det V = %.0f\n', det(U), det(V))
fprintf('U S V^T =\n%s\n', showm(steps{4}))
```

```text
stretches [1.6180 0.6180]
det U = 1, det V = 1
U S V^T =
[ 1  1 ]
[ 0  1 ]
```

## Check

```matlab
check(max(max(abs(steps{4} - A))) < 1e-9, 'rebuilt')
phi = (1 + sqrt(5)) / 2;
check(abs(S(1) - phi) < 1e-9 && abs(S(2) - 1 / phi) < 1e-9, 'golden ratio')
disp('even a shear is turn, stretch, turn')
```

```text
even a shear is turn, stretch, turn
```

### Answer

Yes, always. For the shear the stretches are the golden ratio and its inverse.

## Limits

$U$ or $V$ may be a mirror rather than a turn.

## Exercises

1. The SVD of a positive definite matrix?
2. $A^{-1}$ from (1)?

### Solutions

1. The spectral decomposition: $U = V = Q$.
2. $V\Sigma^{-1}U^\mathsf{T}$.

## Summary

- Every linear map is rotate, stretch along axes, rotate.
