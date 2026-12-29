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

```python
# Helpers of this lesson
import numpy as np
import matplotlib.pyplot as plt
BLUE, ORANGE, GREEN, GRAY, BLACK = '#2a78d6', '#eb6834', '#1b9e5a', '#8c8c8c', '#000000'
def check(condition, what):
    if not condition:
        raise AssertionError('check failed: ' + what)
def num(x, digits=4):
    """A number with at most this many decimals."""
    text = f'{float(x) + 0.0:.{digits}f}'
    if '.' in text:
        text = text.rstrip('0').rstrip('.')
    return '0' if text == '-0' else text
```

```python
from IPython.display import Audio, display
rate, n = 8000, 8000
t = np.arange(n) / rate
x = np.sin(2 * np.pi * 440 * t) + 0.8 * np.sin(2 * np.pi * 550 * t) + 0.6 * np.sin(2 * np.pi * 660 * t)
plt.figure(figsize=(9, 3.5))
plt.plot(t[:400], x[:400], color=BLUE); plt.xlabel('seconds'); plt.title('the chord, 50 ms')
plt.show()
display(Audio(x, rate=rate))
```

![Figure 1](lesson.py_images/cell-003-1.png)

[Listen (WAV)](lesson.py_images/cell-003-2.wav)

## Equations

The samples are coordinates in the standard basis. In the basis of waves,

$$X = Fx \tag{1}$$

a pure tone is a single pair of non-zero coordinates.

## Compute

```python
size = np.abs(np.fft.fft(x))[:n // 2]
peaks = [k for k in range(len(size)) if size[k] > 1000]
for k in peaks:
    print(f'{num(k * rate / n, 6)} Hz, amplitude {num(2 * size[k] / n, 2)}')
```

```text
440 Hz, amplitude 1
550 Hz, amplitude 0.8
660 Hz, amplitude 0.6
```

## Check

```python
check(peaks == [440, 550, 660], 'three notes')
print('A, C sharp and E in just intonation (4 : 5 : 6)')
```

```text
A, C sharp and E in just intonation (4 : 5 : 6)
```

### Answer

440, 550 and 660 Hz: an A major chord in the ratios 4 : 5 : 6.

## Limits

Real notes have overtones, change in time and rarely fit a whole number of periods: one transforms short windows.
