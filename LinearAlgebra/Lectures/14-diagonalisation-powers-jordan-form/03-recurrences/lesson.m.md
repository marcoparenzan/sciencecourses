# 14.3 Fibonacci and other recurrences

**Question.** How fast do the Fibonacci numbers grow?

**You need:** 14.2. **You get:** recurrences as matrix powers.

## The picture

Each step is the same linear movement of the pair $(F_{k+1}, F_k)$.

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
F = [1 1; 1 0];
u = [1; 0];
states = u;
for k = 1:7, u = F * u; states = [states u]; end
phi = (1 + sqrt(5)) / 2;
figure('Position', [100 100 700 500])
plot([0 24], [0 24 / phi], 'Color', '#eb6834', 'DisplayName', 'eigen-direction'), hold on
plot(states(1, :), states(2, :), 'o-', 'Color', '#2a78d6', 'DisplayName', '(F(k+1), F(k))')
grid on, legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$u_{k+1} = \begin{bmatrix}1&1\\1&0\end{bmatrix}u_k, \qquad \lambda = \frac{1 \pm \sqrt5}{2} \tag{1}$$

Hence $F_k = (\varphi^k - \psi^k)/\sqrt5$ with $\varphi \approx 1.618$ and $\psi \approx -0.618$. The $\psi$ part dies out.

## Compute

```matlab
psi_value = 1 - phi;
for k = [10 20 30]
  P = F^k;
  fprintf('F(%d) = %.0f, formula %.3f\n', k, P(1, 2), (phi^k - psi_value^k) / sqrt(5))
end
```

```text
F(10) = 55, formula 55.000
F(20) = 6765, formula 6765.000
F(30) = 832040, formula 832040.000
```

## Check

```matlab
P = F^30;
check(P(1, 2) == 832040, 'F30')
w = eig_sorted(F);
check(abs(real(w(1)) - phi) < 1e-9, 'golden ratio')
disp('growth factor phi')
```

```text
growth factor phi
```

### Answer

By a factor $\varphi = (1+\sqrt5)/2 \approx 1.618$ each step.

## Limits

Doubles hold the integers exactly only up to $2^{53}$: beyond $F_{78}$ use integers.

## Exercises

1. The matrix for $u_{k+1} = 3u_k - 2u_{k-1}$?
2. Its eigenvalues?

### Solutions

1. $\begin{bmatrix}3&-2\\1&0\end{bmatrix}$.
2. 2 and 1.

## Summary

- A linear recurrence is a matrix power; the largest eigenvalue sets the growth.
