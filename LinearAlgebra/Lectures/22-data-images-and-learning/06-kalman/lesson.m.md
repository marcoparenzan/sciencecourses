# 22.6 Kalman's filter as repeated projection

**Question.** How are a prediction and a noisy measurement combined?

**You need:** 10.7, 22.2. **You get:** the filter as weighted least squares, one step at a time.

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
rng(20)
n = 60;
F = [1 1; 0 1];
Q = [0.001 0; 0 0.001];
R = 9;
truth = 0.5 * (0:n - 1);
seen = zeros(1, n);
for k = 1:n, seen(k) = truth(k) + 3 * randn(); end
state = [0; 0];
P = [100 0; 0 100];
estimate = zeros(1, n); speed = zeros(1, n);
for k = 1:n
  state = F * state;
  P = F * P * F' + Q;
  s = P(1, 1) + R;
  gain = [P(1, 1) / s; P(2, 1) / s];
  surprise = seen(k) - state(1);
  state = state + surprise * gain;
  P = P - gain * P(1, :);
  estimate(k) = state(1); speed(k) = state(2);
end
figure('Position', [100 100 900 450])
plot(0:n - 1, seen, 'o', 'Color', '#8c8c8c', 'MarkerSize', 4, 'DisplayName', 'measured'), hold on
plot(0:n - 1, truth, '--', 'Color', '#000000', 'DisplayName', 'true position')
plot(0:n - 1, estimate, 'Color', '#2a78d6', 'LineWidth', 2, 'DisplayName', 'filtered')
xlabel('step'), legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

Predict with the model, then correct by the **surprise** $z - H\hat x$:

$$K = PH^\mathsf{T}(HPH^\mathsf{T} + R)^{-1}, \qquad \hat x \leftarrow \hat x + K(z - H\hat x), \qquad P \leftarrow (I - KH)P \tag{1}$$

It is the orthogonal projection of the state on the measurements, in the inner product of the covariances.

## Compute

```matlab
err = @(e) sqrt(mean((e(11:end) - truth(11:end)) .^ 2));
fprintf('rms error: measurements %s, filter %s\n', num(err(seen), 2), num(err(estimate), 2))
fprintf('estimated speed %s\n', num(speed(end), 3))
```

```text
rms error: measurements 2.28, filter 0.91
estimated speed 0.462
```

## Check

```matlab
check(err(estimate) < err(seen) / 1.7, 'much better than raw data')
check(abs(speed(end) - 0.5) < 0.2, 'speed recovered though never measured')
disp('filtered')
```

```text
filtered
```

### Answer

As a weighted average whose weights come from the two covariances.

## Limits

It needs a linear model and known noise levels; curved models use approximations.

## Exercises

1. $R \to 0$: what is $K$ for the position?
2. $R \to \infty$?

### Solutions

1. 1: believe the measurement.
2. 0: believe the prediction.

## Summary

- Trust is allotted by covariance.
