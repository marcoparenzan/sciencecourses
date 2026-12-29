# 19.7 Filtering is multiplying in the eigenbasis

**Question.** How can a high tone be removed from a sound?

**You need:** 19.6. **You get:** filters as diagonal matrices.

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
```

```matlab
rate = 8000; n = 4096;
time = (0:n - 1) / rate;
low = 56 * rate / n; high = 512 * rate / n;     % whole periods in the block
x = sin(2 * pi * low * time) + 0.5 * sin(2 * pi * high * time);
X = fft(x);
j = 0:n - 1;
Y = X .* (min(j, n - j) * rate / n < 500);
y = real(ifft(Y));
figure('Position', [100 100 900 450])
plot(time(1:200), x(1:200), 'Color', '#8c8c8c', 'DisplayName', 'both tones'), hold on
plot(time(1:200), y(1:200), 'Color', '#2a78d6', 'LineWidth', 2, 'DisplayName', 'filtered')
xlabel('seconds'), legend('Location', 'southeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$y = F^{-1}\,\mathrm{diag}(H)\,F x \tag{1}$$

Change to the basis of waves, multiply each coordinate by its **response** $H$, change back.

## Compute

```matlab
fprintf('tones at %s Hz and %s Hz\n', num(low, 6), num(high, 6))
soundsc(x, rate)
soundsc(y, rate)
```

```text
tones at 109.375 Hz and 1000 Hz
```

[Listen (WAV)](lesson.m_images/cell-005-1.wav)

[Listen (WAV)](lesson.m_images/cell-005-2.wav)

## Check

```matlab
pure = sin(2 * pi * low * time);
check(max(abs(y - pure)) < 1e-9, 'only the low tone is left')
disp('high tone removed')
```

```text
high tone removed
```

### Answer

Transform, set the unwanted coefficients to zero, transform back.

## Limits

A sharp cut rings when the signal is not periodic in the block; real filters have smooth responses and run sample by sample.

## Exercises

1. The response of "do nothing"?
2. Is filtering linear?

### Solutions

1. All ones.
2. Yes.

## Summary

- A filter is a matrix that Fourier makes diagonal.
