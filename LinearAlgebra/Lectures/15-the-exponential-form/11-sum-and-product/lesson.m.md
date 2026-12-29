# 15.11 e^(A+B) is not e^A·e^B

**Question.** When does the exponential of a sum split?

**You need:** 15.5, 3.4. **You get:** the price of not commuting.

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

% A matrix, one row per line, with the columns aligned.
function s = showm(A, digits)
  if nargin < 2, digits = 4; end
  if size(A, 2) == 0, s = '[no columns]'; return, end
  width = zeros(1, size(A, 2));
  for i = 1:size(A, 1)
    for j = 1:size(A, 2), width(j) = max(width(j), length(num(A(i, j), digits))); end
  end
  s = '';
  for i = 1:size(A, 1)
    if i > 1, s = [s sprintf('\n')]; end
    s = [s '['];
    for j = 1:size(A, 2)
      t = num(A(i, j), digits);
      s = [s ' ' repmat(' ', 1, width(j) - length(t) + (j > 1)) t];
    end
    s = [s ' ]'];
  end
end
```

```matlab
A = [0 1; 0 0]; B = [0 0; -1 0];
square = [0 1 1 0; 0 0 1 1];
figure('Position', [100 100 600 600])
image_of = expm(A + B) * square;
fill(image_of(1, :), image_of(2, :), '#2a78d6', 'FaceAlpha', 0.3, 'DisplayName', 'e^(A+B)'), hold on
image_of = expm(A) * expm(B) * square;
fill(image_of(1, :), image_of(2, :), '#eb6834', 'FaceAlpha', 0.3, 'DisplayName', 'e^A e^B')
axis equal, grid on, legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

If $AB = BA$ then $e^{A+B} = e^Ae^B$. Otherwise the second-order terms differ:

$$e^{tA}e^{tB} - e^{t(A+B)} = \tfrac{t^2}{2}(AB - BA) + O(t^3) \tag{1}$$

But in the limit of small alternating steps (Trotter):

$$e^{A+B} = \lim_{n\to\infty}\big(e^{A/n}e^{B/n}\big)^n \tag{2}$$

## Compute

```matlab
fprintf('e^(A+B) =\n%s\n', showm(expm(A + B), 3))
fprintf('e^A e^B =\n%s\n', showm(expm(A) * expm(B), 3))
gap = @(n) max(max(abs((expm(1.0 / n * A) * expm(1.0 / n * B))^n - expm(A + B))));
for n = [1 10 100]
  fprintf('n = %d: largest difference %s\n', n, num(gap(n)))
end
```

```text
e^(A+B) =
[   0.54  0.841 ]
[ -0.841   0.54 ]
e^A e^B =
[  0  1 ]
[ -1  1 ]
n = 1: largest difference 0.5403
n = 10: largest difference 0.0425
n = 100: largest difference 0.0042
```

## Check

```matlab
check(gap(1) > 0.3, 'not equal')
check(gap(1000) < 1e-3, 'Trotter limit')
disp('equal only in the limit, or when they commute')
```

```text
equal only in the limit, or when they commute
```

### Answer

When $A$ and $B$ commute.

## Limits

Commuting is sufficient, not necessary.

## Exercises

1. Is $e^{A}e^{-A} = I$?
2. $e^{2I + B}$?

### Solutions

1. Yes: $A$ commutes with $-A$.
2. $e^2 e^B$.

## Summary

- Order matters in the exponent too.
