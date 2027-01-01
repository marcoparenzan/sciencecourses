# 1.11 Missing samples

**Question.** Some months are empty. What should go there?

**You need:** 1.10. **You get:** ways to fill a gap, and their cost.

## The idea

First ask **why** they are missing: at random (a lost message) or because of the value itself (a sensor that fails when hot). Then choose:

| Method | Fills with | Good for |
|---|---|---|
| leave as missing | nothing | methods that accept it (6.6) |
| carry forward | the last value | states, settings |
| linear interpolation | a straight line | short gaps in smooth series |
| seasonal | same month of nearby years | gaps in seasonal series |

Every filled value is **invented**: mark it, and never count it as evidence. Interpolation reads the future, so it must not be used in a backtest (2.8).

## The picture

Hide five consecutive months of a **simulated** seasonal series and fill them three ways.

```python
import numpy as np
import matplotlib.pyplot as plt

BLUE, ORANGE, GREEN, PURPLE, GRAY = '#2a78d6', '#eb6834', '#1b9e5a', '#8250c4', '#8c8c8c'

def check(condition, what):
    if not condition:
        raise AssertionError('check failed: ' + what)

def column(file, index, dtype=float):
    with open(file) as f:
        return np.array([float(line.split(',')[index]) for line in f.read().split()[1:]], dtype=dtype)

def texts(file, index):
    with open(file) as f:
        return [line.split(',')[index] for line in f.read().split()[1:]]

full, t = column('season.csv', 1), np.arange(144)
first, last = 65, 69
gap = np.arange(first, last + 1)

def fill(values):
    y = full.copy()
    y[gap] = values
    return y

carried = fill(np.full(5, full[first - 1]))
linear = fill(full[first - 1] + (full[last + 1] - full[first - 1]) * (gap - first + 1) / (last - first + 2))
seasonal = fill((full[gap - 12] + full[gap + 12]) / 2)
plt.figure(figsize=(9, 4.5)); plt.plot(t[55:80], full[55:80], color='#000000', linewidth=2, label='true'); plt.plot(t[55:80], carried[55:80], color=GRAY, label='carried forward')
plt.plot(t[55:80], linear[55:80], color=ORANGE, label='linear'); plt.plot(t[55:80], seasonal[55:80], color=BLUE, label='seasonal'); plt.legend(loc='upper left'); plt.xlabel('month')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
for name, y in (('carried forward', carried), ('linear', linear), ('seasonal', seasonal)):
    print(f'{name:<16} mean absolute error in the gap {np.mean(np.abs(full[gap] - y[gap])):.1f}')
```

```text
carried forward  mean absolute error in the gap 10.7
linear           mean absolute error in the gap 12.5
seasonal         mean absolute error in the gap 3.6
```

## Check

The danger of filling: how much smoother does linear interpolation make the series look?

```python
def roughness(y):
    return np.mean(np.abs(y[gap] - y[gap - 1]))

print(f'mean step inside the gap: true {roughness(full):.1f}, interpolated {roughness(linear):.1f}, carried {roughness(carried):.1f}')
check(roughness(linear) < roughness(full), 'interpolation hides variability')
```

```text
mean step inside the gap: true 8.9, interpolated 4.6, carried 0.0
```

### Answer

It depends on the series. With a strong season, carrying forward errs by 10.7, a straight line by 12.5 and the same months of the nearby years by 3.6. Interpolated values also move half as much as real ones (4.6 against 8.9 per step): filled data look calmer than life.

## Limits

One gap is an illustration, not a study. Long gaps cannot be filled credibly by any method: say so, and split the series.

## Exercises

1. Why is zero usually the worst filler?
2. Give a case where the missingness carries information.

### Solutions

1. Zero is a legal value that looks like an event.
2. A meter that stops reporting during a power cut.

## Summary

- Ask why it is missing.
- Filled values are guesses: mark them.
