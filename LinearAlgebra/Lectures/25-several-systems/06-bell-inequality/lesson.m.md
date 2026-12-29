# 25.6 Bell's inequality

**Question.** Could the outcomes of an entangled pair have been decided in advance?

**You need:** 25.3, 23.9. **You get:** the CHSH test.

## The picture

Two observers each pick one of two directions.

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

% An arrow in the plane from start to start + v.
function arrow(v, color, label, start, width)
  if nargin < 3, label = ''; end
  if nargin < 4, start = [0 0]; end
  if nargin < 5, width = 2; end
  quiver(start(1), start(2), v(1), v(2), 0, 'Color', color, 'LineWidth', width, 'DisplayName', label);
  hold on
end

function circle(radius, centre, color, width)
  if nargin < 1, radius = 1; end
  if nargin < 2, centre = [0 0]; end
  if nargin < 3, color = '#8c8c8c'; end
  if nargin < 4, width = 1; end
  t = linspace(0, 2 * pi, 241);
  plot(centre(1) + radius * cos(t), centre(2) + radius * sin(t), 'Color', color, 'LineWidth', width); hold on
end
```

```matlab
direction_of = @(degrees) [cosd(degrees) sind(degrees)];
figure('Position', [100 100 600 600])
circle()
arrow(direction_of(0), '#2a78d6', 'a = 0°'), arrow(direction_of(90), '#2a78d6', 'a'' = 90°'), arrow(direction_of(45), '#eb6834', 'b = 45°'), arrow(direction_of(135), '#eb6834', 'b'' = 135°')
axis equal, xlim([-1.4 1.4]), ylim([-0.3 1.4]), legend('Location', 'southwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

If each particle carried answers $\pm1$ for both directions in advance, then $a(b - b') + a'(b + b') = \pm2$, so

$$|S| = |E(a,b) - E(a,b') + E(a',b) + E(a',b')| \le 2 \tag{1}$$

Quantum mechanics with $(|00\rangle+|11\rangle)/\sqrt2$ gives $E(a,b) = \cos(a - b)$ in the $x$-$z$ plane, and $S = 2\sqrt2$.

## Compute

```matlab
X = [0 1; 1 0];
Z = [1 0; 0 -1];
s = sqrt(0.5);
bell = [s; 0; 0; s];
along = @(deg) cosd(deg) * Z + sind(deg) * X;
E = @(a, b) real(bell' * kron(along(a), along(b)) * bell);
S = E(0, 45) - E(0, 135) + E(90, 45) + E(90, 135);
fprintf('S = %s\n', num(S))
best = 0;
for a1 = [-1 1]
  for a2 = [-1 1]
    for b1 = [-1 1]
      for b2 = [-1 1]
        best = max(best, abs(a1 * b1 - a1 * b2 + a2 * b1 + a2 * b2));
      end
    end
  end
end
fprintf('best with answers fixed in advance: %d\n', best)
```

```text
S = 2.8284
best with answers fixed in advance: 2
```

## Check

```matlab
check(abs(S - 2 * sqrt(2)) < 1e-9 && best == 2, '2 sqrt 2 against 2')
disp('the inequality is violated')
```

```text
the inequality is violated
```

### Answer

No, not by any local assignment: experiments give $S$ well above 2.

## Limits

The violation does not send messages: each observer alone sees pure chance (25.5).

## Exercises

1. $S$ for a product state can reach?
2. $E(a, a)$ here?

### Solutions

1. At most 2.
2. 1: perfect correlation.

## Summary

- Correlations of entangled pairs exceed what stored answers allow.
