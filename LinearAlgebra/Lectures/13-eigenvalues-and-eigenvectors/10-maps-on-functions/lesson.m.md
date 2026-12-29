# 13.10 Eigenvectors of maps on functions

**Question.** Which functions does the second derivative only rescale, if they vanish at 0 and $\pi$?

**You need:** 13.1, 6.7. **You get:** eigenfunctions, computed with a matrix.

## The picture

Sample a function at $n$ points: $-d^2/dx^2$ becomes a matrix with 2 on the diagonal and $-1$ beside it.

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
n = 50;
h = pi / (n + 1);
x = (1:n) * h;
D = (2 * eye(n) - diag(ones(n-1, 1), 1) - diag(ones(n-1, 1), -1)) / (h * h);
[values, vectors] = eig_sorted(D);
values = real(values); vectors = real(vectors);
figure('Position', [100 100 800 450])
colours = {'#2a78d6', '#eb6834', '#1b9e5a'};
for k = 1:3
  plot(x, vectors(:, n - k + 1), 'Color', colours{k}, 'LineWidth', 2, 'DisplayName', sprintf('mode %d', k)), hold on
end
plot([0 pi], [0 0], 'Color', '#8c8c8c'), legend('Location', 'southwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$-\frac{d^2}{dx^2}\sin kx = k^2 \sin kx, \qquad \sin k0 = \sin k\pi = 0 \tag{1}$$

The eigenvalues are $1, 4, 9, \dots$ and the eigenvectors are sines: the shapes of a vibrating string.

## Compute

```matlab
smallest = values(n:-1:n-3);
fprintf('smallest eigenvalues of the matrix: %s\n', show(smallest, 3))
```

```text
smallest eigenvalues of the matrix: [1 3.995 8.974 15.919]
```

## Check

```matlab
squares = [1; 4; 9; 16];
check(max(abs(smallest - squares) ./ squares) < 0.01, 'close to k^2')
mode2 = vectors(:, n - 1);
sine = sin(2 * x');
check(abs(abs(dot(mode2, sine)) / norm(sine) - 1) < 1e-9, 'mode 2 is sin 2x')
disp('sines')
```

```text
sines
```

### Answer

$\sin kx$, rescaled by $-k^2$.

## Limits

The matrix only approximates the derivative: high modes are increasingly wrong.

## Exercises

1. Eigenfunctions of $d/dx$ with no boundary condition?
2. Why does the boundary condition matter?

### Solutions

1. $e^{\lambda x}$, for every $\lambda$.
2. It selects which values of $\lambda$ are allowed.

## Summary

- Functions have eigenvectors too; differential operators become matrices.
