# 20.1 Floating point: what is stored

**Question.** Why is $0.1 + 0.2$ not equal to $0.3$ in a computer?

**You need:** 1.2. **You get:** what a `double` can and cannot hold.

## The picture

The representable numbers are dense near zero and sparse far from it.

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
values = [(1 + m / 8) * 2.0 ** e for e in range(-2, 3) for m in range(8)]
plt.figure(figsize=(9, 2.5))
plt.plot(values, np.zeros(len(values)), 'o', color=BLUE, markersize=4)
plt.title('a toy format with 3 bits of fraction')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

A `double` is $\pm(1.f)\times2^e$ with 52 bits of $f$. Every operation returns the nearest such number:

$$\mathrm{fl}(a \circ b) = (a \circ b)(1 + \delta), \qquad |\delta| \le u = 2^{-53} \approx 1.1\times10^{-16} \tag{1}$$

$0.1$ has an infinite binary expansion, so it is already rounded when typed.

## Compute

```python
print(f'0.1 + 0.2 = {0.1 + 0.2:.17g}')
print(f'0.3       = {0.3:.17g}')
print(f'(1e16 + 1) - 1e16 = {num((1e16 + 1) - 1e16)}')
print(f'as float, 0.1 = {float(np.float32(0.1)):.17g}')
```

```text
0.1 + 0.2 = 0.30000000000000004
0.3       = 0.29999999999999999
(1e16 + 1) - 1e16 = 0
as float, 0.1 = 0.10000000149011612
```

## Check

```python
check(0.1 + 0.2 != 0.3 and abs(0.1 + 0.2 - 0.3) < 1e-16, 'off by less than 1e-16')
check(1.0 + 2.0 ** -53 == 1.0 and 1.0 + 2.0 ** -52 != 1.0, 'the spacing at 1')
print('compare with a tolerance')
```

```text
compare with a tolerance
```

### Answer

Each of the three numbers is rounded to a binary fraction, and the rounded sum differs from the rounded 0.3 in the last bit.

## Limits

Rounding errors are small one at a time; 20.2 is about when they grow.

## Exercises

1. Is $0.5 + 0.25 == 0.75$?
2. Is addition associative?

### Solutions

1. Yes: all are exact binary fractions.
2. No: $(10^{16} + 1) + 1 \ne 10^{16} + 2$.

## Summary

- About 16 digits, relative; compare with tolerances.
