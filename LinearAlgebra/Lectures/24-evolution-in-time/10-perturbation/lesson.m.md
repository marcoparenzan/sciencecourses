# 24.10 Perturbation theory

**Question.** How does a small coupling $\epsilon$ shift the levels of $\mathrm{diag}(1, 3)$?

**You need:** 16.8, 24.4. **You get:** eigenvalues near known ones.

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
```

```matlab
eps_values = linspace(0, 1.5, 100);
levels = @(e) sort(eig([1 e; e 3]), 'descend');
upper_level = zeros(size(eps_values)); lower_level = zeros(size(eps_values));
for k = 1:numel(eps_values)
  w = levels(eps_values(k));
  upper_level(k) = w(1); lower_level(k) = w(2);
end
figure('Position', [100 100 800 500])
plot(eps_values, upper_level, 'Color', '#2a78d6', 'LineWidth', 2, 'DisplayName', 'exact'), hold on
plot(eps_values, lower_level, 'Color', '#2a78d6', 'LineWidth', 2)
plot(eps_values, 3 + eps_values .^ 2 / 2, '--', 'Color', '#eb6834', 'DisplayName', 'second order')
plot(eps_values, 1 - eps_values .^ 2 / 2, '--', 'Color', '#eb6834')
xlabel('coupling ε'), ylabel('energy'), legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

For $H = H_0 + \epsilon V$ with non-degenerate levels $E_n^0$:

$$E_n \approx E_n^0 + \epsilon V_{nn} + \epsilon^2\sum_{m\ne n}\frac{|V_{mn}|^2}{E_n^0 - E_m^0} \tag{1}$$

Here $E \approx 1 - \epsilon^2/2$ and $3 + \epsilon^2/2$: **levels repel**.

## Compute

```matlab
for e = [0.1 0.5 1.5]
  w = levels(e);
  fprintf('ε = %g: exact %s, second order %s\n', e, num(w(2), 5), num(1 - e * e / 2, 5))
end
```

```text
ε = 0.1: exact 0.99501, second order 0.995
ε = 0.5: exact 0.88197, second order 0.875
ε = 1.5: exact 0.19722, second order -0.125
```

## Check

```matlab
w = levels(0.1);
check(abs(w(2) - (1 - 0.005)) < 1e-4, 'good for small coupling')
w = levels(1.5);
check(abs(w(2) - (1 - 1.125)) > 0.1, 'poor for large coupling')
disp('levels repel')
```

```text
levels repel
```

### Answer

The lower moves down and the upper up, both by about $\epsilon^2/2$.

## Limits

The series needs $\epsilon|V_{mn}|$ small against the level spacing; degenerate levels need diagonalising $V$ among them first.

## Exercises

1. First-order shift here, and why?
2. Exact eigenvalues?

### Solutions

1. Zero: $V$ has zero diagonal.
2. $2 \pm \sqrt{1+\epsilon^2}$.

## Summary

- Small couplings shift levels by computable amounts.
