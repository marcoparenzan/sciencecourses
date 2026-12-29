# 26.13 Data and machine learning

**Question.** In which direction does a cloud of points vary most?

**You need:** 10.6, 17.3, 16.2.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Fit a line or a model | design matrix | least squares (10.6) |
| Reduce the number of variables | data matrix | SVD, principal components (17.5) |
| Recommend films or products | users × items | low rank (17.5) |
| Neural networks | weight matrices | composition with a bend (3.1) |
| Training | Hessian matrix | gradient descent, eigenvalues (16.7) |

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

% An arrow in the plane from start to start + v.
function arrow(v, color, label, start, width)
  if nargin < 3, label = ''; end
  if nargin < 4, start = [0 0]; end
  if nargin < 5, width = 2; end
  quiver(start(1), start(2), v(1), v(2), 0, 'Color', color, 'LineWidth', width, 'DisplayName', label);
  hold on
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
rng(9)
cloud = zeros(200, 2);
for i = 1:200
  a = 2 * randn(); b = 0.5 * randn();
  cloud(i, :) = [a * 0.8 - b * 0.6, a * 0.6 + b * 0.8];
end
X = cloud - mean(cloud);
[U, S, V] = svd_signed(X);
first = V(:, 1);
figure('Position', [100 100 600 600])
plot(cloud(:, 1), cloud(:, 2), 'o', 'Color', '#8c8c8c', 'MarkerSize', 3), hold on
arrow(first * S(1) / sqrt(199) * 2, '#2a78d6', 'first component')
arrow(V(:, 2) * S(2) / sqrt(199) * 2, '#eb6834', 'second')
axis equal, grid on, legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

Centre the data (subtract the mean), one point per row of $X$, and factor $X = U\Sigma V^\mathsf{T}$. The rows of $V^\mathsf{T}$ are the **principal directions**; $\sigma_k^2/(n-1)$ is the variance along them.

## Compute

```matlab
fprintf('direction %s, share of variance %s\n', show(first, 3), num(S(1) ^ 2 / (S(1) ^ 2 + S(2) ^ 2), 3))
```

```text
direction [-0.794 -0.608], share of variance 0.931
```

## Check

```matlab
check(abs(abs(dot(first, [0.8; 0.6])) - 1) < 0.01, 'close to the direction used to build the data')
disp('main direction recovered')
```

```text
main direction recovered
```

### Answer

Along the first right singular vector: here close to $(0.8, 0.6)$ (the sign of a direction is arbitrary), with more than 90 % of the variance.

## Limits

Principal components find straight directions only, and depend on the units of the variables.
