# 26.9 Error-correcting codes and ciphers

**Question.** One bit of a 7-bit word arrives wrong. Which one?

**You need:** 7.2, 6.5.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Detect and correct errors | parity-check matrix over 0 and 1 | null space (7.2) |
| QR codes, discs, space probes | matrices over finite fields | elimination (5.1) |
| Classical matrix ciphers | invertible matrix modulo 26 | inverse (5.5) |
| Sharing a secret among several people | Vandermonde matrix | solve (5.3) |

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
def show(v, digits=None):
    """A vector on one line: four decimals, or at most this many."""
    values = np.asarray(v).flatten()
    if digits is None:
        return '[' + ' '.join(f'{float(x) + 0.0:.4f}' for x in values) + ']'
    return '[' + ' '.join(num(x, digits) for x in values) + ']'
```

```python
H = np.array([[0, 0, 0, 1, 1, 1, 1], [0, 1, 1, 0, 0, 1, 1], [1, 0, 1, 0, 1, 0, 1]])
plt.figure(figsize=(7, 3.5))
plt.imshow(H, extent=(0.5, 7.5, 0, 3), interpolation='nearest', aspect='auto')
plt.title('column j is the number j written in binary')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

Arithmetic with $1 + 1 = 0$. A valid word satisfies $Hc = 0$. If bit $j$ flips, the received word is $r = c + e_j$ and

$$Hr = He_j = \text{column } j \text{ of } H \tag{1}$$

which spells $j$.

## Compute

```python
sent = np.array([0, 1, 1, 0, 0, 1, 1])
received = sent.copy()
received[4] = 1 - received[4]
syndrome = (H @ received) % 2
position = int(4 * syndrome[0] + 2 * syndrome[1] + syndrome[2])
print(f'syndrome {show(syndrome, 0)}: bit {position} is wrong')
```

```text
syndrome [1 0 1]: bit 5 is wrong
```

## Check

```python
check(np.all((H @ sent) % 2 == 0), 'a valid word')
check(position == 5, 'bit 5')
received[position - 1] = 1 - received[position - 1]
check(np.array_equal(received, sent), 'corrected')
print('corrected')
```

```text
corrected
```

### Answer

The fifth: the syndrome is 101, five in binary.

## Limits

This code corrects one error in seven bits; two errors are corrected wrongly.
