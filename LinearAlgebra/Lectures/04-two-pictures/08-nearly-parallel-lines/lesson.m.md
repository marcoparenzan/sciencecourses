# 4.8 Nearly parallel lines: small errors, large changes

**Question.** We change one number of a system by $0.001$. Can the solution jump from $(1, 1)$ to $(0, 2)$?

**You need:** 4.1. **You get:** what an ill-conditioned system is.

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
```

```matlab
t = linspace(-1, 3);
figure
plot(t, 2 - t, 'Color', '#2a78d6', 'LineWidth', 1.5, 'DisplayName', 'x + y = 2'), hold on
plot(t, (2.001 - t) / 1.001, 'Color', '#eb6834', 'LineWidth', 1.5, 'DisplayName', 'x + 1.001 y = 2.001')
plot(t, (2.002 - t) / 1.001, 'Color', '#1b9e5a', 'LineWidth', 1.5, 'DisplayName', 'x + 1.001 y = 2.002')
plot([1 0], [1 2], 'o', 'Color', '#000000')
grid on, legend('Location', 'northeast'), title('three lines that look like one')
```

![Figure 1](lesson.m_images/cell-003-1.png)

The lines are so close to parallel that the eye cannot separate them, yet they meet far apart.

## Equations

$$\begin{bmatrix}1&1\\1&1.001\end{bmatrix} x = \begin{bmatrix}2\\ b_2\end{bmatrix} \tag{1}$$

Subtracting the rows, $0.001\,y = b_2 - 2$: the error in $b_2$ is divided by $0.001$, that is multiplied by **1000**.

## Compute

```matlab
function s = scientific(value)
  s = sprintf('%.2E', value);
  s = strrep(strrep(s, 'E-', 'E-0'), 'E+', 'E+0');
end

A = [1 1; 1 1.001];
x1 = A \ [2; 2.001];
x2 = A \ [2; 2.002];
fprintf('b2 = 2.001: %s\n', show(x1, 4))
fprintf('b2 = 2.002: %s\n', show(x2, 4))
relative_b = 0.001 / norm([2 2.001]);
relative_x = norm(x2 - x1) / norm(x1);
fprintf('relative change of b %s, of x %s: %.0f times larger\n', scientific(relative_b), scientific(relative_x), relative_x / relative_b)
```

```text
b2 = 2.001: [1 1]
b2 = 2.002: [0 2]
relative change of b 3.53E-004, of x 1.00E+000: 2829 times larger
```

## Check

```matlab
check(abs(x1(1) - 1) < 1e-9 && abs(x2(1)) < 1e-9 && abs(x2(2) - 2) < 1e-9, 'the two solutions')
fprintf('determinant %s\n', num(det(A)))
```

```text
determinant 0.001
```

### Answer

Yes. The change of the solution is about 2800 times larger, in relative terms, than the change of the data.

## Limits

A small determinant alone is not the sign: $0.001\,I$ has a tiny determinant and behaves perfectly. The right measure is the condition number (17.8).

## Exercises

1. What would the factor be with $1.000001$ in place of $1.001$?
2. Are perpendicular lines sensitive?

### Solutions

1. About a thousand times worse.
2. No: errors are not amplified.

## Summary

- Nearly parallel rows, or columns, make the solution sensitive.
- The trouble is in the problem, not in the method of solving.
