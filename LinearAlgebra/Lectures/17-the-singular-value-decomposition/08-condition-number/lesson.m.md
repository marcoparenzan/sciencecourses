# 17.8 Norms and the condition number

**Question.** How much can a small error in $b$ grow in the solution of a nearly singular system?

**You need:** 17.1. **You get:** $\sigma_{\max}/\sigma_{\min}$.

## The picture

Two almost parallel lines: a tiny shift moves the crossing far.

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
figure('Position', [100 100 700 500])
x = linspace(-1, 3, 2);
plot(x, 2 - x, 'Color', '#2a78d6', 'DisplayName', 'x + y = 2'), hold on
plot(x, (2 - x) / 1.05, 'Color', '#eb6834', 'DisplayName', 'x + 1.05 y = 2')
plot(x, (2.1 - x) / 1.05, '--', 'Color', '#eb6834', 'DisplayName', 'x + 1.05 y = 2.1')
grid on, legend('Location', 'southwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$\|A\| = \sigma_{\max}$ is the largest stretch. The **condition number** is

$$\kappa(A) = \sigma_{\max}/\sigma_{\min} \tag{1}$$

and relative errors obey $\dfrac{|\delta x|}{|x|} \le \kappa\,\dfrac{|\delta b|}{|b|}$.

## Compute

```matlab
A = [1 1; 1 1.05];
S = svd(A);
x1 = A \ [2; 2];
x2 = A \ [2; 2.1];
fprintf('condition number %s\n', num(S(1) / S(2), 1))
fprintf('x for b = (2, 2):   %s\n', show(x1, 3))
fprintf('x for b = (2, 2.1): %s\n', show(x2, 3))
```

```text
condition number 82
x for b = (2, 2):   [2 0]
x for b = (2, 2.1): [0 2]
```

## Check

```matlab
grow = norm(x2 - x1) / norm(x1) / (0.1 / norm([2 2]));
fprintf('the error grew %s times\n', num(grow, 1))
check(grow <= S(1) / S(2) + 1e-9 && grow > 20, 'bounded by kappa, and large')
```

```text
the error grew 40 times
```

### Answer

Up to $\kappa \approx 82$ times here; a change of 5 % in one equation moves the solution from $(2,0)$ to $(0,2)$.

## Limits

The bound is the worst case; a particular error may hardly grow.

## Exercises

1. $\kappa$ of a rotation?
2. Does multiplying $A$ by 100 change $\kappa$?

### Solutions

1. 1.
2. No.

## Summary

- $\kappa$ measures how close the ellipse is to a segment.
