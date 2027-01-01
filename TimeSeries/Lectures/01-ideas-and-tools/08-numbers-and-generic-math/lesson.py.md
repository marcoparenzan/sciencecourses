# 1.8 The numbers that carry a series

**Question.** The same data and the same formula: can the type of the numbers change the answer?

**You need:** 1.1. **You get:** binary and decimal floating point.

## The idea

A computer keeps a fixed number of digits. In **binary** floating point (`float16`, `float32`, `float64`) the digits are bits, and 0.1 has no exact form. Python's `decimal` module works in decimal digits, so 0.1 is exact.

| Type | Bytes | About how many decimal digits | Largest value |
|---|---|---|---|
| `float16` | 2 | 3 | 65 504 |
| `float32` | 4 | 7 | $3.4\cdot10^{38}$ |
| `float64` | 8 | 16 | $1.8\cdot10^{308}$ |

The C# version of this lesson goes further: .NET has the IEEE 754 decimal types `Decimal32`, `Decimal64` and `Decimal128`, and **generic math** runs one method on all six types.

## The picture

Four values near a level $L$: $L+0.1,\ L+0.2,\ L+0.3,\ L+0.4$. Their shape does not depend on $L$: the mean is $L+0.25$ and $\rho_1 = 0.25$, exactly.

## Compute

```python
import numpy as np
from decimal import Decimal

def check(condition, what):
    if not condition:
        raise AssertionError('check failed: ' + what)

def probe(level, dtype):
    v = np.array([float(f'{level}.{i}') for i in range(1, 5)], dtype=dtype)
    mean = v.mean(dtype=dtype)
    c = v - mean
    bottom = np.sum(c * c, dtype=dtype)
    rho = f'{np.sum(c[1:] * c[:-1], dtype=dtype) / bottom:.4f}' if bottom > 0 else 'none: the series is constant'
    print(f'{v.dtype.name:<8} {v.dtype.itemsize} bytes   mean {str(mean):<22} rho1 {rho}')

for level in ('0', '1000000'):
    print(f'level {level}')
    for dtype in (np.float16, np.float32, np.float64):
        probe(level, dtype)
```

```text
level 0
float16  2 bytes   mean 0.2499                 rho1 0.2502
float32  4 bytes   mean 0.25                   rho1 0.2500
float64  8 bytes   mean 0.25                   rho1 0.2500
level 1000000
float16  2 bytes   mean inf                    rho1 none: the series is constant
float32  4 bytes   mean 1.00000025e+06         rho1 0.3000
float64  8 bytes   mean 1000000.2499999999     rho1 0.2500
```

The famous sum, and the difference between **reading** a decimal number and **converting** one that was already binary.

```python
print('float64 ', 0.1 + 0.2, 0.1 + 0.2 == 0.3)
print('Decimal ', Decimal('0.1') + Decimal('0.2'), Decimal('0.1') + Decimal('0.2') == Decimal('0.3'))
print('Decimal read from text:      ', Decimal('0.1'))
print('Decimal converted from float:', Decimal(0.1))
```

```text
float64  0.30000000000000004 False
Decimal  0.3 True
Decimal read from text:       0.1
Decimal converted from float: 0.1000000000000000055511151231
```

## Check

Subtract the level first, and even `float` recovers $\rho_1 = 0.25$, provided the subtraction is done before the digits are lost.

```python
wide = [Decimal(f'1000000.{i}') - Decimal('1000000') for i in range(1, 5)]
v = np.array([float(x) for x in wide], dtype=np.float32)
c = v - v.mean()
rho = np.sum(c[1:] * c[:-1]) / np.sum(c * c)
print(f'float32 {rho:.4f}')
check(abs(rho - 0.25) < 1e-6, 'centring first saves the answer')
```

```text
float32 0.2500
```

### Answer

Yes, when the level is large compared with the movements.

- `float16` overflows: the sum of the values is beyond 65 504.
- `float32` does not fail and is wrong: 0.3000 instead of 0.25.
- `float64` gets 0.25; its mean shows the binary rounding, 1000000.2499999999.

And `Decimal(0.1)` is 0.1000000000000000055…: a number that has been through binary does not become exact again. Read it from text.

## Limits

Decimal arithmetic is much slower than `float64`. It does not make $1/3$ or a square root exact. Use it where the input is decimal and must stay so; for statistics on measured signals `float64` is the usual choice.

## Exercises

1. Which types can hold the level 100 000?
2. Why does `float32` give $\rho_1$ other than 0.25 at level 1 000 000, although it does not fail?

### Solutions

1. All but `float16`, whose largest value is 65 504.
2. Near a million, neighbouring `float32` values are 0.0625 apart. The inputs are rounded to that grid, so the formula works on other data.

## Summary

- The type fixes how many digits survive, and in which base.
- Remove a large level before narrowing.
