# 26.2 Sound and music

**Question.** Which three notes are in this chord?

**You need:** 19.4, 19.7.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Which tones are present | Fourier matrix | change of basis (19.4) |
| Equalisers, noise removal | diagonal in the Fourier basis | filtering (19.7) |
| Echo and reverberation | circulant or Toeplitz matrix | convolution (19.6) |
| Audio compression | cosine basis | truncation (19.8) |
| Vibrating strings and drums | stiffness matrix | eigenvalues (13.10, 16.9) |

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
rate = 8000; n = 8000;
t = (0:n - 1) / rate;
x = sin(2 * pi * 440 * t) + 0.8 * sin(2 * pi * 550 * t) + 0.6 * sin(2 * pi * 660 * t);
figure('Position', [100 100 900 350])
plot(t(1:400), x(1:400), 'Color', '#2a78d6'), xlabel('seconds'), title('the chord, 50 ms')
soundsc(x, rate)
```

[Listen (WAV)](lesson.m_images/cell-003-1.wav)

![Figure 1](lesson.m_images/cell-003-2.png)

## Equations

The samples are coordinates in the standard basis. In the basis of waves,

$$X = Fx \tag{1}$$

a pure tone is a single pair of non-zero coordinates.

## Compute

```matlab
amplitude_of = abs(fft(x));
amplitude_of = amplitude_of(1:n / 2);
peaks = find(amplitude_of > 1000) - 1;
for k = peaks
  fprintf('%s Hz, amplitude %s\n', num(k * rate / n, 6), num(2 * amplitude_of(k + 1) / n, 2))
end
```

```text
440 Hz, amplitude 1
550 Hz, amplitude 0.8
660 Hz, amplitude 0.6
```

## Check

```matlab
check(isequal(peaks, [440 550 660]), 'three notes')
disp('A, C sharp and E in just intonation (4 : 5 : 6)')
```

```text
A, C sharp and E in just intonation (4 : 5 : 6)
```

### Answer

440, 550 and 660 Hz: an A major chord in the ratios 4 : 5 : 6.

## Limits

Real notes have overtones, change in time and rarely fit a whole number of periods: one transforms short windows.
