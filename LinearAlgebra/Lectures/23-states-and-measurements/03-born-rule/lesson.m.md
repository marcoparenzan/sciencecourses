# 23.3 Amplitudes and the Born rule

**Question.** A qubit is in $0.6|0\rangle + 0.8i|1\rangle$. What does measuring it give?

**You need:** 23.2, 9.3. **You get:** probabilities from amplitudes.

## The picture

Simulate a thousand measurements.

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
psi = [0.6; 0.8i];
rng(10)
shots = 1000;
ones_seen = sum(rand(1, shots) < abs(psi(2)) ^ 2);
figure('Position', [100 100 600 400])
bar([0 1], [(shots - ones_seen) / shots, ones_seen / shots], 'FaceColor', '#2a78d6', 'EdgeColor', 'none', 'DisplayName', '1000 shots'), hold on
plot([0 1], [0.36 0.64], 'o', 'Color', '#000000', 'MarkerSize', 10, 'DisplayName', 'Born rule')
ylim([0 0.9]), xlabel('outcome'), legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

**Rule 2.** Measuring in the basis $|k\rangle$ gives outcome $k$ with probability

$$p_k = |\langle k|\psi\rangle|^2 \tag{1}$$

and the state becomes $|k\rangle$ afterwards. The probabilities add to 1 because $|\psi\rangle$ has length 1 (Pythagoras).

## Compute

```matlab
fprintf('p0 = %s, p1 = %s\n', num(abs(psi(1)) ^ 2, 2), num(abs(psi(2)) ^ 2, 2))
fprintf('observed frequency of 1: %s\n', num(ones_seen / shots, 3))
```

```text
p0 = 0.36, p1 = 0.64
observed frequency of 1: 0.644
```

## Check

```matlab
check(abs(norm(psi) ^ 2 - 1) < 1e-12, 'normalised')
check(abs(ones_seen / shots - 0.64) < 0.05, 'frequency near the probability')
disp('0 with 36 %, 1 with 64 %')
```

```text
0 with 36 %, 1 with 64 %
```

### Answer

0 with probability 0.36, 1 with probability 0.64, at random each time.

## Limits

One measurement gives one bit and destroys the rest: $\alpha$ and $\beta$ cannot be read from a single copy.

## Exercises

1. Measure again at once: what?
2. Probabilities for $(1+i)|0\rangle/2 + |1\rangle/\sqrt2$?

### Solutions

1. The same outcome.
2. Both $\tfrac12$.

## Summary

- Probability is the squared modulus of the amplitude.
