# 11.7 Cramer's rule and the adjugate

**Question.** Solve $2x - y = 1$, $x + y = 5$ using areas only.

**You need:** 11.3, 4.2. **You get:** a formula for the solution.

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

% An arrow in the plane from start to start + v.
function arrow(v, color, label, start, width)
  if nargin < 3, label = ''; end
  if nargin < 4, start = [0 0]; end
  if nargin < 5, width = 2; end
  quiver(start(1), start(2), v(1), v(2), 0, 'Color', color, 'LineWidth', width, 'DisplayName', label);
  hold on
end
```

```matlab
a1 = [2; 1]; a2 = [-1; 1]; b = [1; 5];
figure('Position', [100 100 1000 450])
subplot(1, 2, 1), fill([0 a1(1) a1(1)+a2(1) a2(1)], [0 a1(2) a1(2)+a2(2) a2(2)], '#2a78d6', 'FaceAlpha', 0.4), hold on, arrow(a1, '#2a78d6'), arrow(a2, '#eb6834'), axis equal, grid on, xlim([-2 4]), ylim([-1 6]), title('on a1, a2: area 3')
subplot(1, 2, 2), fill([0 b(1) b(1)+a2(1) a2(1)], [0 b(2) b(2)+a2(2) a2(2)], '#eb6834', 'FaceAlpha', 0.4), hold on, arrow(b, '#000000'), arrow(a2, '#eb6834'), axis equal, grid on, xlim([-2 4]), ylim([-1 7]), title('on b, a2: area 6')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

Since $b = x a_1 + y a_2$, linearity gives $\det[b\;a_2] = x\det[a_1\;a_2]$: the term with $a_2$ twice vanishes. So

$$x = \frac{\det[b\;a_2]}{\det A}, \qquad y = \frac{\det[a_1\;b]}{\det A} \tag{1}$$

The same idea gives $A^{-1} = \operatorname{adj}(A)/\det A$, the adjugate being the transposed matrix of cofactors.

## Compute

```matlab
D = @(u, v) u(1) * v(2) - u(2) * v(1);
x = D(b, a2) / D(a1, a2); y = D(a1, b) / D(a1, a2);
fprintf('areas %d, %d, %d: x = %s, y = %s\n', D(a1, a2), D(b, a2), D(a1, b), num(x), num(y))
```

```text
areas 3, 6, 9: x = 2, y = 3
```

## Check

```matlab
s = [a1 a2] \ b;
fprintf('Solve: %s\n', show(s, 4))
check(x == 2 && y == 3 && norm(s - [2; 3]) < 1e-12, '(2, 3)')
```

```text
Solve: [2 3]
```

### Answer

$x = 6/3 = 2$, $y = 9/3 = 3$.

## Limits

Cramer's rule is for theory and for 2×2 or 3×3 by hand. For larger systems it is far slower and less accurate than elimination.

## Exercises

1. What does (1) say when $\det A = 0$?
2. Write the adjugate of $\begin{bmatrix}a&b\\c&d\end{bmatrix}$.

### Solutions

1. Nothing: the rule needs $\det A \ne 0$.
2. $\begin{bmatrix}d&-b\\-c&a\end{bmatrix}$.

## Summary

- Each unknown is a ratio of areas or volumes.
