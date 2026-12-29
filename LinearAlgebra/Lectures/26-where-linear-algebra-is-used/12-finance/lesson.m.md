# 26.12 Finance

**Question.** How should money be split between two assets to make the risk as small as possible?

**You need:** 16.5, 16.8.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Risk of a portfolio | covariance matrix | quadratic form (16.3) |
| Least risk, or best return for a risk | covariance matrix | solve (5.3) |
| Common factors behind many prices | returns matrix | principal components (17.5) |
| Pricing without arbitrage | payoff matrix | column space (7.1) |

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
```

```matlab
S = [0.04 0.006; 0.006 0.09];
w1 = linspace(0, 1, 101);
risk = zeros(size(w1));
for k = 1:numel(w1)
  a = [w1(k); 1 - w1(k)];
  risk(k) = sqrt(a' * S * a);
end
best = S \ [1; 1];
w = best / sum(best);
least = sqrt(w' * S * w);
figure('Position', [100 100 700 450])
plot(w1, risk, 'Color', '#2a78d6', 'LineWidth', 2), hold on
plot(w(1), least, 'o', 'Color', '#000000', 'MarkerSize', 9, 'DisplayName', 'least risk')
xlabel('share in asset 1'), ylabel('standard deviation'), legend('Location', 'northeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

With covariance $\Sigma$ the variance is $w^\mathsf{T}\Sigma w$. Minimising it with $\sum w = 1$ gives

$$w = \frac{\Sigma^{-1}\mathbf{1}}{\mathbf{1}^\mathsf{T}\Sigma^{-1}\mathbf{1}} \tag{1}$$

## Compute

```matlab
fprintf('shares %s, standard deviation %s\n', show(w, 4), num(least))
```

```text
shares [0.7119 0.2881], standard deviation 0.1738
```

## Check

```matlab
check(least <= min(risk) + 1e-9, 'no mix on the curve is safer')
check(least < 0.2, 'safer than either asset alone')
disp('diversification')
```

```text
diversification
```

### Answer

About 71 % and 29 %: safer than holding either one alone.

## Limits

The numbers are invented for the example. Real covariances are estimated from past data and change; this is not investment advice.
