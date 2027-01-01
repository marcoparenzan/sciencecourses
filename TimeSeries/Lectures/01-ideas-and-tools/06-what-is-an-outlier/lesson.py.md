# 1.6 What is an outlier

**Question.** How far from usual is far, and who decides what is usual?

**You need:** mean, median, 1.2. **You get:** scores, thresholds, and how to measure a detector.

## The idea

An **outlier** is a value that does not fit what could be expected. In time the expectation comes from the **past**, and there are several kinds: a **spike** (one value), a **burst** or level change (many), a change in the **spread**.

A **score** says how unusual $y_t$ is against a window $W_t$ of past values. With mean and standard deviation:

$$z_t = \frac{y_t - \mathrm{mean}(W_t)}{\mathrm{std}(W_t)} \tag{1}$$

The trouble: once an outlier enters the window, it moves the mean and inflates the standard deviation, and **hides** the next one. The median and the **MAD** (median of the distances from the median) barely move, as long as fewer than half the values are bad:

$$z^{rob}_t = \frac{y_t - \mathrm{med}(W_t)}{1.4826\;\mathrm{MAD}(W_t)} \tag{2}$$

The factor makes MAD equal to $\sigma$ for normal data.

A score is not yet an alarm. An alarm needs a threshold, and preferably two (**hysteresis**): it starts above the high one and ends below the low one.

## The picture

500 samples of a **simulated** sensor: two spikes close to each other and a burst of 20 samples.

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

y, truth = column('sensor.csv', 1), column('sensor.csv', 2)
t = np.arange(500)
plt.figure(figsize=(9, 4.2)); plt.plot(t, y, color=GRAY, linewidth=1); plt.xlabel('sample'); plt.ylabel('value')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

Both scores on a window of 60 past samples.

```python
def score(v, window, robust, min_samples=10):
    out = np.zeros(len(v))
    for i in range(len(v)):
        past = v[max(0, i - window):i]
        if len(past) < min_samples:
            continue
        if robust:
            centre = np.median(past)
            scale = 1.4826 * np.median(np.abs(past - centre))
        else:
            centre, scale = past.mean(), past.std(ddof=1)
        out[i] = (v[i] - centre) / max(scale, 1e-9)
    return out

z, robust = score(y, 60, False), score(y, 60, True)
plt.figure(figsize=(9, 4)); plt.plot(t, z, color=ORANGE, linewidth=1, label='mean and std'); plt.plot(t, robust, color=BLUE, linewidth=1, label='median and MAD')
plt.plot(t, np.full(500, 4.0), '--', color=GRAY, label='threshold'); plt.xlabel('sample'); plt.ylabel('score'); plt.legend(loc='upper left')
plt.show()
for i in (150, 152, 300, 310, 319):
    print(f'sample {i}: z = {z[i]:5.1f}   robust = {robust[i]:5.1f}')
```

![Figure 2](lesson.py_images/cell-006-1.png)

```text
sample 150: z =   9.9   robust =   9.9
sample 152: z =   5.6   robust =   9.2
sample 300: z =   4.0   robust =   4.2
sample 310: z =   2.5   robust =   3.9
sample 319: z =   1.7   robust =   2.4
```

From scores to alarms: enter above 4, leave below 2. Then count, sample by sample, what was caught.

$$\text{precision} = \frac{\text{alarmed and truly odd}}{\text{alarmed}}, \qquad \text{recall} = \frac{\text{alarmed and truly odd}}{\text{truly odd}} \tag{3}$$

```python
def judge(name, s):
    alarm, active = np.zeros(len(s), dtype=bool), False
    for i, value in enumerate(s):
        if not active and abs(value) >= 4:
            active = True
        elif active and abs(value) < 2:
            active = False
        alarm[i] = active
    hit = np.sum(alarm & (truth == 1))
    print(f'{name:<15} alarmed {alarm.sum():3}  precision {hit / alarm.sum():.2f}  recall {hit / truth.sum():.2f}')

judge('mean and std', z)
judge('median and MAD', robust)
```

```text
mean and std    alarmed  10  precision 1.00  recall 0.45
median and MAD  alarmed  20  precision 1.00  recall 0.91
```

## Check

Equation (2) by hand at one sample.

```python
past = y[240:300]
median = np.median(past)
by_hand = (y[300] - median) / (1.4826 * np.median(np.abs(past - median)))
print(f'by hand {by_hand:.3f}, function {robust[300]:.3f}')
check(abs(by_hand - robust[300]) < 1e-9, 'same score')
```

```text
by hand 4.200, function 4.200
```

### Answer

The window and the score decide. Both see the first spike. The second, two samples later, falls from 9.2 with median and MAD to 5.6 with mean and standard deviation, which the first spike has inflated. In the burst the difference is larger: recall 0.45 against 0.91, both with precision 1. The first samples of a long burst are easy; as the burst fills the window it starts to look usual, for both scores.

## Limits

Both scores assume that the usual level is constant inside the window. With a season or a trend, score what is left after removing them (part 9). And an unusual value is not always a wrong one.

## Exercises

1. Raise the entry threshold to 6. Which moves more, precision or recall?
2. Why must the window hold **past** values only?

### Solutions

1. Fewer alarms: recall can only fall or stay; precision usually rises. Try it by changing `enter`.
2. An alarm is wanted when the value arrives. A window that reads the future also gives a better score in the test than the detector will ever reach in use (lesson 2.8).

## Summary

- Usual comes from the past; median and MAD resist what they are looking for.
- Score, then thresholds with hysteresis, then precision and recall against known cases.
