# 21.7 Non-negative matrices: Perron-Frobenius

**Question.** Must a matrix with positive entries have a positive eigenvector?

**You need:** 13.8. **You get:** the theorem behind rankings and populations.

## The picture

The positive quadrant is mapped inside itself, narrower each time.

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
A = [2 1; 1 3];
figure('Position', [100 100 600 600])
colours = {'#8c8c8c', '#2a78d6', '#eb6834', '#1b9e5a'};
for k = 0:3
  a = A ^ k * [1; 0];
  b = A ^ k * [0; 1];
  arrow(a / norm(a), colours{k + 1}, sprintf('after %d', k)), arrow(b / norm(b), colours{k + 1})
end
axis equal, xlim([-0.1 1.3]), ylim([-0.1 1.3]), legend('Location', 'northeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

For a matrix with all entries positive:

1. the spectral radius is itself an eigenvalue, simple and strictly larger in size than the others;
2. its eigenvector can be taken positive;
3. no other eigenvector is positive.

$$\min_i \sum_j a_{ij} \le \rho(A) \le \max_i \sum_j a_{ij} \tag{1}$$

## Compute

```matlab
[w, V] = eig_sorted(A);
fprintf('eigenvalues %s\n', cx(w))
fprintf('eigenvectors:\n%s\n', showmc(V))
```

```text
eigenvalues [3.618  1.382]
eigenvectors:
[ 0.5257   0.8507 ]
[ 0.8507  -0.5257 ]
```

## Check

```matlab
check(real(V(1, 1)) > 0 && real(V(2, 1)) > 0 && real(V(1, 2)) * real(V(2, 2)) < 0, 'one positive, one mixed')
check(real(w(1)) >= 3 && real(w(1)) <= 4 && abs(w(1)) > abs(w(2)), 'between the row sums')
disp('Perron eigenvalue')
```

```text
Perron eigenvalue
```

### Answer

Yes, exactly one up to scale, belonging to the largest eigenvalue.

## Limits

With zeros allowed one needs the matrix to be irreducible, and for strict dominance also aperiodic.

## Exercises

1. $\rho$ of a stochastic matrix?
2. Does $\begin{bmatrix}0&1\\1&0\end{bmatrix}$ have a strictly dominant eigenvalue?

### Solutions

1. 1.
2. No: $1$ and $-1$.

## Summary

- Positivity guarantees a leading, positive direction.
