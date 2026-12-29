# 23.7 Expectation and variance

**Question.** What is the average of $Z$ over many measurements of $\cos\frac\theta2|0\rangle+\sin\frac\theta2|1\rangle$, and how much do results scatter?

**You need:** 23.6, 16.3. **You get:** averages as quadratic forms.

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
```

```matlab
th = linspace(0, 180, 181);
average = cosd(th);
spread = abs(sind(th));
figure('Position', [100 100 800 450])
fill([th fliplr(th)], [average - spread, fliplr(average + spread)], '#2a78d6', 'FaceAlpha', 0.2), hold on
plot(th, average, 'Color', '#2a78d6', 'LineWidth', 2, 'DisplayName', '<Z> with ± one standard deviation')
xlabel('θ, degrees'), legend('Location', 'southwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$\langle A\rangle = \langle\psi|A|\psi\rangle, \qquad \Delta A^2 = \langle A^2\rangle - \langle A\rangle^2 \tag{1}$$

The variance is zero exactly on the eigenvectors. For $Z$: $\langle Z\rangle = \cos\theta$, $\Delta Z = |\sin\theta|$.

## Compute

```matlab
Z = [1 0; 0 -1];
t = pi / 3;
psi = [cos(t / 2); sin(t / 2)];
m1 = real(psi' * Z * psi);
m2 = real(psi' * Z * Z * psi);
fprintf('<Z> = %s, ΔZ = %s\n', num(m1), num(sqrt(m2 - m1 * m1)))
rng(11)
shots = 2 * (rand(1, 20000) < abs(psi(1)) ^ 2) - 1;
fprintf('sampled: mean %s, deviation %s\n', num(mean(shots), 3), num(std(shots, 1), 3))
```

```text
<Z> = 0.5, ΔZ = 0.866
sampled: mean 0.506, deviation 0.863
```

## Check

```matlab
check(abs(m1 - 0.5) < 1e-12 && abs(sqrt(m2 - m1 * m1) - sqrt(3) / 2) < 1e-12, 'formulae')
check(abs(mean(shots) - m1) < 0.02, 'sampling agrees')
disp('mean cos θ')
```

```text
mean cos θ
```

### Answer

The average is $\cos\theta$, the standard deviation $|\sin\theta|$.

## Limits

The average need not be a possible result: here results are only $\pm1$.

## Exercises

1. $\langle X\rangle$ for this state?
2. $\Delta Z$ on $|0\rangle$?

### Solutions

1. $\sin\theta$.
2. 0.

## Summary

- Averages are $\langle\psi|A|\psi\rangle$.
