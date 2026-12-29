# 25.10 The quantum Fourier transform

**Question.** How does a state with period 4 among 16 look after a Fourier transform?

**You need:** 19.4, 25.7. **You get:** period finding, the heart of Shor's algorithm.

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

% A vertical line with a dot on top for each sample.
function stems(x, y, color)
  for k = 1:numel(x)
    plot([x(k) x(k)], [0 y(k)], 'Color', color), hold on
  end
  plot(x, y, 'o', 'Color', color)
end
```

```matlab
N = 16;
state = double(mod((0:N - 1)', 4) == 1);
state = state / norm(state);
F = fft(eye(N))' / sqrt(N);
out = F * state;
figure('Position', [100 100 900 500])
subplot(2, 1, 1), stems(0:N - 1, abs(state) .^ 2, '#2a78d6'), title('before: period 4, starting at 1')
subplot(2, 1, 2), stems(0:N - 1, abs(out) .^ 2, '#eb6834'), title('after: multiples of 16/4')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$\mathrm{QFT}\,|j\rangle = \frac1{\sqrt N}\sum_k e^{2\pi ijk/N}|k\rangle \tag{1}$$

A shift of the input only changes phases, so the output probabilities show the **period**: peaks at multiples of $N/r$. On $n$ qubits it takes about $n^2/2$ gates.

## Compute

```matlab
found = find(abs(out) > 1e-9)' - 1;
for k = found
  fprintf('outcome %d: probability %s\n', k, num(abs(out(k + 1)) ^ 2, 2))
end
H = sqrt(0.5) * [1 1; 1 -1];
one = eye(2);
controlled = diag([1 1 1 1i]);
swap = [1 0 0 0; 0 0 1 0; 0 1 0 0; 0 0 0 1];
circuit = swap * kron(one, H) * controlled * kron(H, one);
```

```text
outcome 0: probability 0.25
outcome 4: probability 0.25
outcome 8: probability 0.25
outcome 12: probability 0.25
```

## Check

```matlab
check(isequal(found, [0 4 8 12]), 'multiples of 4')
check(max(max(abs(circuit - 0.5 * fft(eye(4))'))) < 1e-12, 'two qubits: H, controlled phase, H, swap')
disp('the period shows')
```

```text
the period shows
```

### Answer

Probability $\tfrac14$ on each of 0, 4, 8, 12, and nothing elsewhere.

## Limits

The amplitudes cannot be read out: one measurement gives one peak, and the period is inferred from a few.

## Exercises

1. Output for a constant state?
2. Peaks for period 2?

### Solutions

1. Only $|0\rangle$.
2. 0 and 8.

## Summary

- The QFT is the DFT matrix, built from few gates.
