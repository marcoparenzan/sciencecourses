# 26.8 Telecommunications

**Question.** Two antennas send, two receive, and the signals mix. How are they separated?

**You need:** 5.1, 12.9, 17.8.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Several antennas (MIMO) | complex channel matrix | solve, SVD (17.3) |
| Sharing frequencies (OFDM) | Fourier matrix | FFT (19.5) |
| Orthogonal codes for many users | orthogonal matrix | projection (10.1) |
| Channel equalisation | convolution matrix | least squares (10.6) |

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

% A complex number as a+bi, or a list of them, with at most this many decimals.
function s = cx(z, digits)
  if nargin < 2, digits = 4; end
  if numel(z) > 1
    s = '[';
    for k = 1:numel(z)
      if k > 1, s = [s '  ']; end
      s = [s cx(z(k), digits)];
    end
    s = [s ']'];
    return
  end
  re = num(real(z), digits); im = num(imag(z), digits);
  if strcmp(im, '0'), s = re; return, end
  if strcmp(im, '1'), unit = 'i'; elseif strcmp(im, '-1'), unit = '-i'; else, unit = [im 'i']; end
  if strcmp(re, '0'), s = unit; elseif unit(1) == '-', s = [re unit]; else, s = [re '+' unit]; end
end
```

```matlab
H = [1, 0.5i; 0.4i, 0.9];
sent = [1 + 1i; -1 + 1i];
rng(8)
noise = zeros(2, 1);
for k = 1:2
  a = randn(); b = randn();
  noise(k) = a + 1i * b;
end
received = H * sent + 0.05 * noise;
recovered = H \ received;
figure('Position', [100 100 600 600])
plot(real(sent), imag(sent), 'o', 'Color', '#000000', 'MarkerSize', 10, 'DisplayName', 'sent'), hold on
plot(real(received), imag(received), 'x', 'Color', '#eb6834', 'MarkerSize', 10, 'DisplayName', 'received')
plot(real(recovered), imag(recovered), 'x', 'Color', '#2a78d6', 'MarkerSize', 8, 'DisplayName', 'recovered')
axis equal, xlim([-2.5 2.5]), ylim([-2.5 2.5]), grid on, legend('Location', 'southeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$y = Hx + \text{noise} \tag{1}$$

with complex entries: each path attenuates and shifts the phase. If $H$ is known, solve; the noise is amplified by at most the condition number of $H$.

## Compute

```matlab
fprintf('recovered %s\n', cx(recovered, 2))
decided = sign(real(recovered)) + 1i * sign(imag(recovered));
fprintf('decided   %s\n', cx(decided))
```

```text
recovered [1.02+1.04i  -1.08+0.93i]
decided   [1+i  -1+i]
```

## Check

```matlab
check(max(abs(decided - sent)) == 0, 'all symbols right')
disp('two streams on the same frequency')
```

```text
two streams on the same frequency
```

### Answer

By solving the $2\times2$ complex system and then rounding to the nearest symbol.

## Limits

The channel must be estimated, it changes in time, and with nearly parallel columns the two streams cannot be told apart.
