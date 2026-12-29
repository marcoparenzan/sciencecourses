# 14.4 Stability of repeated steps

**Question.** When does $x_{k+1} = Ax_k$ die out?

**You need:** 14.2, 13.6. **You get:** the spectral radius.

## The picture

```matlab
% Helpers of this lesson
function check(condition, what)
  if ~condition, error('check failed: %s', what); end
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
names = {'radius 0.9', 'radius 1', 'radius 1.1'}; radii = [0.9 1.0 1.1];
step_of = @(r) r * [cos(0.4) -sin(0.4); sin(0.4) cos(0.4)];
colours = {'#2a78d6', '#8c8c8c', '#eb6834'};
figure('Position', [100 100 600 600])
for k = 1:3
  x = [1; 0];
  path_of = x;
  for i = 1:30, x = step_of(radii(k)) * x; path_of = [path_of x]; end
  plot(path_of(1, :), path_of(2, :), 'Color', colours{k}, 'DisplayName', names{k}), hold on
end
axis equal, grid on, legend('Location', 'southwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

The **spectral radius** is $\rho(A) = \max_k |\lambda_k|$. Then

$$A^k \to 0 \iff \rho(A) < 1 \tag{1}$$

With $\rho > 1$ some starts grow without bound. With $\rho = 1$ the eigenvectors decide.

## Compute

```matlab
B = [0.5 10; 0 0.5];
powers = [1 5 10 40];
norms = zeros(1, 4);
for k = 1:4, P = B^powers(k); norms(k) = max(abs(P(:))); end
fprintf('rho = 0.5, largest entry of B^k at k = 1,5,10,40: [%.3G %.3G %.3G %.3G]\n', norms(1), norms(2), norms(3), norms(4))
```

```text
rho = 0.5, largest entry of B^k at k = 1,5,10,40: [10 3.12 0.195 7.28E-10]
```

## Check

```matlab
for k = 1:3
  w = eig_sorted(step_of(radii(k)));
  check(abs(abs(w(1)) - radii(k)) < 1e-9, names{k})
end
check(norms(1) > 5 && norms(4) < 1e-8, 'grows before it dies')
disp('decay if and only if rho < 1')
```

```text
decay if and only if rho < 1
```

### Answer

When every eigenvalue has modulus below 1.

## Limits

The limit says nothing about the way there: $B$ above first grows, and much.

## Exercises

1. $\rho$ of a rotation?
2. Does $\begin{bmatrix}1&1\\0&1\end{bmatrix}^k$ stay bounded?

### Solutions

1. 1.
2. No: the corner entry is $k$.

## Summary

- $\rho < 1$: everything dies out, though perhaps not at once.
