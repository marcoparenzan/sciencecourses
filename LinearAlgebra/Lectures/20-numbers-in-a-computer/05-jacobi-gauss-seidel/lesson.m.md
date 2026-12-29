# 20.5 Iterative solvers: Jacobi and Gauss-Seidel

**Question.** How can a system be solved by repeatedly correcting a guess?

**You need:** 14.4, 4.1. **You get:** the simplest iterations and when they converge.

## The picture

Gauss-Seidel moves to one line, then to the other.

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
A = [2 1; 1 2];
b = [3; 3];
x = [3; 2];
path = x;
for k = 1:5
  x(1) = (b(1) - x(2)) / 2; path(:, end + 1) = x;
  x(2) = (b(2) - x(1)) / 2; path(:, end + 1) = x;
end
figure('Position', [100 100 600 600])
s = linspace(0, 3, 2);
plot(s, 3 - 2 * s, 'Color', '#8c8c8c'), hold on
plot(s, (3 - s) / 2, 'Color', '#8c8c8c')
plot(path(1, :), path(2, :), 'o-', 'Color', '#2a78d6', 'DisplayName', 'Gauss-Seidel')
axis equal, xlim([0 3.2]), ylim([0 2.6]), legend('Location', 'northeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

Split $A = M - N$ with $M$ easy, and iterate $Mx_{k+1} = Nx_k + b$. The error obeys $e_{k+1} = M^{-1}Ne_k$, so it converges exactly when

$$\rho(M^{-1}N) < 1 \tag{1}$$

Jacobi: $M$ = diagonal. Gauss-Seidel: $M$ = lower triangle.

## Compute

```matlab
jacobi = inv([2 0; 0 2]) * [0 -1; -1 0];
seidel = inv([2 0; 1 2]) * [0 -1; 0 0];
rho = @(M) max(abs(eig(M)));
fprintf('spectral radius: Jacobi %s, Gauss-Seidel %s\n', num(rho(jacobi), 3), num(rho(seidel), 3))
fprintf('after 5 sweeps: %s\n', show(x, 6))
```

```text
spectral radius: Jacobi 0.5, Gauss-Seidel 0.25
after 5 sweeps: [0.998047 1.000977]
```

## Check

```matlab
check(abs(rho(jacobi) - 0.5) < 1e-6 && abs(rho(seidel) - 0.25) < 1e-6, '1/2 and 1/4')
check(abs(x(1) - 1) < 0.01 && abs(x(2) - 1) < 0.01, 'converging to (1,1)')
disp('Gauss-Seidel twice as fast here')
```

```text
Gauss-Seidel twice as fast here
```

### Answer

Solve each equation for its own unknown using the latest values of the others, and repeat.

## Limits

It may diverge. Diagonal dominance, or (for Gauss-Seidel) positive definiteness, guarantees convergence.

## Exercises

1. Swap the two equations: what happens?
2. Cost of one sweep for a sparse matrix?

### Solutions

1. The radius becomes 2: divergence.
2. Proportional to the non-zeros.

## Summary

- Convergence is a spectral radius below 1.
