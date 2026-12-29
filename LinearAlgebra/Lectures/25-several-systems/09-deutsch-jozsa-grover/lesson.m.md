# 25.9 Deutsch-Jozsa and Grover

**Question.** How many queries find one marked item among 64?

**You need:** 25.7, 9.6. **You get:** two algorithms as rotations and interference.

## The picture

Grover is two mirrors, so a rotation.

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
function a = zero_amplitude(f)
  a = 0;
  for x = 0:7
    if f(x) == 0, a = a + 1; else, a = a - 1; end
  end
  a = a / 8;
end

N = 64; marked = 42;
state = ones(1, N) / sqrt(N);
success = state(marked + 1) ^ 2;
for k = 1:12
  state(marked + 1) = -state(marked + 1);
  state = 2 * mean(state) - state;
  success(end + 1) = state(marked + 1) ^ 2;
end
figure('Position', [100 100 800 450])
plot(0:numel(success) - 1, success, 'o-', 'Color', '#2a78d6')
xlabel('queries'), ylabel('probability of the marked item')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

Each step reflects in the marked direction, then about the uniform state: two mirrors make a rotation by $2\theta$, with $\sin\theta = 1/\sqrt N$. So

$$p_k = \sin^2\big((2k+1)\theta\big) \tag{1}$$

best near $k = \tfrac\pi4\sqrt N$. **Deutsch-Jozsa**: a Hadamard, one query, a Hadamard tell a constant $f$ from a balanced one, since the amplitude of $|0\rangle$ is the average of $(-1)^{f(x)}$.

## Compute

```matlab
[top, k] = max(success);
best = k - 1;
fprintf('best after %d queries: %s\n', best, num(top))
fprintf('Deutsch-Jozsa, amplitude of 0: constant %s, balanced %s\n', num(zero_amplitude(@(x) 1)), num(zero_amplitude(@(x) mod(x, 2))))
```

```text
best after 6 queries: 0.9966
Deutsch-Jozsa, amplitude of 0: constant -1, balanced 0
```

## Check

```matlab
th = asin(1 / sqrt(N));
for k = 0:12
  check(abs(success(k + 1) - sin((2 * k + 1) * th) ^ 2) < 1e-12, 'formula')
end
check(best == 6 && top > 0.99, 'six queries')
check(abs(zero_amplitude(@(x) 1)) == 1 && zero_amplitude(@(x) mod(x, 2)) == 0, 'one query decides')
disp('six instead of about 32')
```

```text
six instead of about 32
```

### Answer

Six, with success above 99 %; an ordinary search needs about 32 on average.

## Limits

The speed-up is quadratic, not exponential, and querying too long makes the result worse.

## Exercises

1. Queries for a million items?
2. What happens at 12 queries here?

### Solutions

1. About $785$.
2. The probability is low again: the rotation has overshot.

## Summary

- Arrange interference so wrong answers cancel.
