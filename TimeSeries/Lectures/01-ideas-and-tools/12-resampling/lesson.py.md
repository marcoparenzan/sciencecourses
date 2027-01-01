# 1.12 Resampling and aggregation

**Question.** Hourly data, daily decisions. How to pass from one to the other?

**You need:** 1.10. **You get:** changing the time step without fooling yourself.

## The idea

**Aggregating** to a longer step needs a rule that respects the quantity:

| Quantity | Rule |
|---|---|
| a flow or count (energy, pieces) | **sum** |
| a state (temperature, level) | **mean**, or the last value |
| a risk (peak current) | **max** |

Aggregation removes noise and also everything faster than the new step: the daily season disappears from daily data. Going the other way, to a shorter step, creates no information.

Taking one sample in $k$ instead of averaging can create false slow oscillations (**aliasing**).

## The picture

Eight weeks of **simulated** hourly load, and the daily mean and maximum.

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

y = column('hourly.csv', 1)
days = y.reshape(56, 24)
mean, peak, noon = days.mean(axis=1), days.max(axis=1), days[:, 12]
day = np.arange(56)
plt.figure(figsize=(9, 6))
plt.subplot(2, 1, 1); plt.plot(np.arange(1344) / 24, y, color=BLUE, linewidth=0.8); plt.title('hourly')
plt.subplot(2, 1, 2); plt.plot(day, mean, color=BLUE, linewidth=2, label='daily mean'); plt.plot(day, peak, color=ORANGE, linewidth=2, label='daily max'); plt.plot(day, noon, color=GRAY, label='only the value at noon'); plt.legend(loc='upper right'); plt.xlabel('day')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

What happens to the memory at one day and one week.

```python
def corr(v, k):
    c = v - v.mean()
    return np.sum(c[k:] * c[:-k]) / np.sum(c * c)

print(f'hourly series: r1 = {corr(y, 1):.2f}, r12 = {corr(y, 12):.2f}, r24 = {corr(y, 24):.2f}')
print(f'daily means:   r1 = {corr(mean, 1):.2f}, r7 = {corr(mean, 7):.2f}')
```

```text
hourly series: r1 = 0.95, r12 = -0.40, r24 = 0.78
daily means:   r1 = 0.32, r7 = 0.87
```

## Check

Sums are preserved by aggregation, in decimal arithmetic exactly.

```python
total, by_day = y.sum(), days.sum(axis=1).sum()
print(f'total {total:.4f}, sum of daily totals {by_day:.4f}')
check(abs(total - by_day) < 1e-6, 'sums preserved')
```

```text
total 134390.5620, sum of daily totals 134390.5620
```

### Answer

Choose the rule from the quantity. Hourly load remembers one day before ($r_{24}=0.78$); daily means remember the week ($r_7=0.87$) and the daily cycle is gone. Totals agree exactly only in decimal arithmetic: `double` and `float` differ in the last digits.

## Limits

Days, weeks and months have different lengths: compare monthly totals with care, or use means per day. Aggregate first and you may never see the anomaly of 9.4.

## Exercises

1. Which rule for the level of a tank? For litres pumped?
2. Why does the noon value alone hide the weekend less than it hides the night?

### Solutions

1. Mean or last value; sum.
2. At noon weekends and weekdays differ, while nothing is known about the other 23 hours.

## Summary

- Sum flows, average states, take maxima for risks.
- Aggregation loses the faster patterns.
