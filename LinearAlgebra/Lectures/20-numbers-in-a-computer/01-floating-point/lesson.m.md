# 20.1 Floating point: what is stored

**Question.** Why is $0.1 + 0.2$ not equal to $0.3$ in a computer?

**You need:** 1.2. **You get:** what a `double` can and cannot hold.

## The picture

The representable numbers are dense near zero and sparse far from it.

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
```

```matlab
values = [];
for e = -2:2
  for m = 0:7
    values(end + 1) = (1 + m / 8) * 2 ^ e;
  end
end
figure('Position', [100 100 900 250])
plot(values, zeros(size(values)), 'o', 'Color', '#2a78d6', 'MarkerSize', 4)
title('a toy format with 3 bits of fraction')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

A `double` is $\pm(1.f)\times2^e$ with 52 bits of $f$. Every operation returns the nearest such number:

$$\mathrm{fl}(a \circ b) = (a \circ b)(1 + \delta), \qquad |\delta| \le u = 2^{-53} \approx 1.1\times10^{-16} \tag{1}$$

$0.1$ has an infinite binary expansion, so it is already rounded when typed.

## Compute

```matlab
fprintf('0.1 + 0.2 = %.17g\n', 0.1 + 0.2)
fprintf('0.3       = %.17g\n', 0.3)
fprintf('(1e16 + 1) - 1e16 = %s\n', num((1e16 + 1) - 1e16))
fprintf('as float, 0.1 = %.17g\n', double(single(0.1)))
```

```text
0.1 + 0.2 = 0.30000000000000004
0.3       = 0.29999999999999999
(1e16 + 1) - 1e16 = 0
as float, 0.1 = 0.10000000149011612
```

## Check

```matlab
check(0.1 + 0.2 ~= 0.3 && abs(0.1 + 0.2 - 0.3) < 1e-16, 'off by less than 1e-16')
check(1.0 + 2 ^ -53 == 1.0 && 1.0 + 2 ^ -52 ~= 1.0, 'the spacing at 1')
disp('compare with a tolerance')
```

```text
compare with a tolerance
```

### Answer

Each of the three numbers is rounded to a binary fraction, and the rounded sum differs from the rounded 0.3 in the last bit.

## Limits

Rounding errors are small one at a time; 20.2 is about when they grow.

## Exercises

1. Is $0.5 + 0.25 == 0.75$?
2. Is addition associative?

### Solutions

1. Yes: all are exact binary fractions.
2. No: $(10^{16} + 1) + 1 \ne 10^{16} + 2$.

## Summary

- About 16 digits, relative; compare with tolerances.
