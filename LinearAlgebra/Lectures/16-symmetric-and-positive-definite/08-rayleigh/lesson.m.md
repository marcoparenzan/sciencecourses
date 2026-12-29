# 16.8 The Rayleigh quotient

**Question.** What is the largest value of $x^\mathsf{T}Ax$ on the unit circle?

**You need:** 16.2. **You get:** eigenvalues as maxima.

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
A = [3 1; 1 2];
[w, Q] = eig_sorted(A);
w = real(w); Q = real(Q);
th = linspace(0, 360, 361);
R = @(x) (x' * A * x) / (x' * x);
values = zeros(size(th));
for k = 1:numel(th), values(k) = R([cosd(th(k)); sind(th(k))]); end
figure('Position', [100 100 800 450])
plot(th, values, 'Color', '#2a78d6', 'LineWidth', 2), hold on
plot([0 360], [w(1) w(1)], '--', 'Color', '#eb6834', 'DisplayName', 'largest eigenvalue')
plot([0 360], [w(2) w(2)], '--', 'Color', '#1b9e5a', 'DisplayName', 'smallest eigenvalue')
xlabel('direction, degrees'), legend('Location', 'northeast'), ylim([1 4.5])
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$R(x) = \frac{x^\mathsf{T}Ax}{x^\mathsf{T}x}, \qquad \lambda_{\min} \le R(x) \le \lambda_{\max} \tag{1}$$

because in eigen-coordinates $R$ is a weighted average of the eigenvalues. The extremes are reached at the eigenvectors, where the slope is zero.

## Compute

```matlab
fprintf('max %s, min %s\n', num(max(values)), num(min(values)))
fprintf('eigenvalues %s\n', show(w, 4))
```

```text
max 3.618, min 1.382
eigenvalues [3.618 1.382]
```

## Check

```matlab
check(abs(max(values) - w(1)) < 1e-3 && abs(min(values) - w(2)) < 1e-3, 'extremes')
check(abs(R(Q(:, 1)) - w(1)) < 1e-9, 'reached at the eigenvector')
disp('largest value = largest eigenvalue')
```

```text
largest value = largest eigenvalue
```

### Answer

The largest eigenvalue, $(5+\sqrt5)/2 \approx 3.618$.

## Limits

For non-symmetric matrices the quotient sees only the symmetric part.

## Exercises

1. An error of order $\epsilon$ in $x$ near an eigenvector: what error in $R$?
2. Maximum of $R$ for $\mathrm{diag}(1,5,2)$?

### Solutions

1. Of order $\epsilon^2$.
2. 5.

## Summary

- Eigenvalues solve optimisation problems.
