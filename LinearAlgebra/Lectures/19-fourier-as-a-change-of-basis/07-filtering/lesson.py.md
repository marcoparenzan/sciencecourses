# 19.7 Filtering is multiplying in the eigenbasis

**Question.** How can a high tone be removed from a sound?

**You need:** 19.6. **You get:** filters as diagonal matrices.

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
rate, n = 8000, 4096
time = np.arange(n) / rate
low, high = 56.0 * rate / n, 512.0 * rate / n     # whole periods in the block
x = np.sin(2 * np.pi * low * time) + 0.5 * np.sin(2 * np.pi * high * time)
X = np.fft.fft(x)
j = np.arange(n)
Y = np.where(np.minimum(j, n - j) * rate / n < 500, X, 0)
y = np.fft.ifft(Y).real
plt.figure(figsize=(9, 4.5))
plt.plot(time[:200], x[:200], color=GRAY, label='both tones'); plt.plot(time[:200], y[:200], color=BLUE, linewidth=2, label='filtered')
plt.xlabel('seconds'); plt.legend(loc='lower right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$y = F^{-1}\,\mathrm{diag}(H)\,F x \tag{1}$$

Change to the basis of waves, multiply each coordinate by its **response** $H$, change back.

## Compute

```python
print(f'tones at {num(low, 6)} Hz and {num(high, 6)} Hz')
display(Audio(x, rate=rate))
display(Audio(y, rate=rate))
```

[Listen (WAV)](lesson.py_images/cell-005-1.wav)

[Listen (WAV)](lesson.py_images/cell-005-2.wav)

```text
tones at 109.375 Hz and 1000 Hz
```

## Check

```python
pure = np.sin(2 * np.pi * low * time)
check(np.abs(y - pure).max() < 1e-9, 'only the low tone is left')
print('high tone removed')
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
