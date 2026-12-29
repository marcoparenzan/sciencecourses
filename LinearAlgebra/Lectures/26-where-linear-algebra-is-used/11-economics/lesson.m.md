# 26.11 Economics

**Question.** Two industries use each other's products. How much must each produce to leave 50 and 30 units for consumers?

**You need:** 5.5, 14.4.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Input-output of an economy | consumption matrix | solve with I − A (5.5) |
| Prices that clear markets | exchange matrix | eigenvector (13.1) |
| Best mix under constraints | constraint matrix | linear programming |
| Trends and forecasts | design matrix | least squares (10.6) |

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
A = [0.2 0.3; 0.4 0.1];
demand = [50; 30];
rounds = demand;
for k = 1:8
  rounds(:, end + 1) = demand + A * rounds(:, end);
end
step = 0:size(rounds, 2) - 1;
figure('Position', [100 100 700 450])
plot(step, rounds(1, :), 'o-', 'Color', '#2a78d6', 'DisplayName', 'industry 1'), hold on
plot(step, rounds(2, :), 'o-', 'Color', '#eb6834', 'DisplayName', 'industry 2')
xlabel('rounds of orders'), legend('Location', 'southeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

Producing $x$ consumes $Ax$. What is left must meet the demand:

$$(I - A)x = d, \qquad x = d + Ad + A^2d + \cdots \tag{1}$$

The series converges because $\rho(A) < 1$.

## Compute

```matlab
x = (eye(2) - A) \ demand;
fprintf('production %s\n', show(x, 3))
```

```text
production [90 73.333]
```

## Check

```matlab
check(abs(x(1) - 90) < 1e-9 && abs(x(2) - 220 / 3) < 1e-9, '90 and 73.33')
check(max(abs(eig(A))) < 1, 'productive economy')
disp('demand met')
```

```text
demand met
```

### Answer

90 and 73.33 units.

## Limits

Fixed proportions, no capacity limits and no prices: a first model.
