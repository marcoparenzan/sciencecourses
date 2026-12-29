# 26.19 Heat, diffusion and fields

**Question.** A rod is held at 100 degrees at one end and 0 at the other. What is the temperature along it, and how does it get there?

**You need:** 13.10, 15.6.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Steady temperature, electrostatics | discrete Laplacian | sparse solve (5.9) |
| Cooling and diffusion in time | discrete Laplacian | exponential (15.6) |
| Waves | discrete Laplacian | normal modes (16.9) |
| Fluids and weather | very large sparse matrices | iterative solvers |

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
n = 9;
L = zeros(n, n);
for i = 1:n
  L(i, i) = -2;
  if i > 1, L(i, i - 1) = 1; L(i - 1, i) = 1; end
end
b = zeros(n, 1);
b(1) = 100;
steady = -L \ b;
x = (1:n)';
figure('Position', [100 100 800 450])
for t = [1 5 20]
  plot(x, steady - expm(t * L) * steady, 'Color', '#8c8c8c', 'DisplayName', sprintf('t = %d', t)), hold on
end
plot(x, steady, 'o-', 'Color', '#2a78d6', 'LineWidth', 2, 'DisplayName', 'steady')
xlabel('position'), legend('Location', 'northeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

With $L$ the second differences and $b$ the hot end:

$$u' = Lu + b, \qquad u_\infty = -L^{-1}b, \qquad u(t) = u_\infty - e^{Lt}u_\infty \tag{1}$$

starting from a cold rod.

## Compute

```matlab
rates = sort(eig(L), 'descend');
fprintf('steady temperatures %s\n', show(steady, 1))
fprintf('slowest rate %s\n', num(rates(1)))
```

```text
steady temperatures [90 80 70 60 50 40 30 20 10]
slowest rate -0.0979
```

## Check

```matlab
check(max(abs(steady - 10 * (10 - x))) < 1e-9, 'a straight line from 90 to 10')
check(all(rates < 0), 'everything relaxes')
disp('linear profile')
```

```text
linear profile
```

### Answer

A straight line from 100 to 0, approached at a pace set by the smallest eigenvalue.

## Limits

One dimension and a uniform rod; in two or three the matrices grow quickly.
