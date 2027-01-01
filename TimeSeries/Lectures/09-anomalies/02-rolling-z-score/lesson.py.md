# 9.2 Rolling z-score

**Question.** Compare each value with the recent past. What can go wrong?

**You need:** 9.1, 1.4. **You get:** the simplest live detector, and how it fails.

## The idea

Take the mean and standard deviation of the previous $w$ samples, the present one excluded:

$$s_t = \frac{y_t - \bar y_{t-w..t-1}}{\mathrm{sd}_{t-w..t-1}} \tag{1}$$

Flag $|s_t|>k$, with $k$ from 3 to 5. It adapts to slow changes and needs no model.

Its weakness is **masking**. A spike that enters the window inflates both the mean and, much more, the standard deviation: the next anomaly, even a large one, looks ordinary. And a long anomaly becomes the new normal within $w$ samples.

## The picture

Window 60, threshold 4.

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

def runs(mark):
    out, i, n = [], 0, len(mark)
    while i < n:
        if mark[i] != 0:
            j = i
            while j + 1 < n and mark[j + 1] != 0:
                j += 1
            out.append((i, j))
            i = j
        i += 1
    return out

def show(spans):
    return ' '.join(f'{a}-{b}' for a, b in spans)

def dots(x, y, mark, label):
    keep = [i for i in range(len(y)) if mark[i] != 0]
    plt.plot(x[keep], y[keep], 'o', color=ORANGE, markersize=3, label=label)

def median(v):
    s = sorted(v)
    n = len(s)
    return s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2

def rolling_z(y, window, min_samples=10, floor=1e-9):
    score = np.zeros(len(y))
    for t in range(min_samples, len(y)):
        past = y[max(0, t - window):t]
        score[t] = (y[t] - past.mean()) / max(past.std(ddof=1), floor)
    return score

def robust_z(y, window, min_samples=10, floor=1e-9, freeze=0.0):
    values, score, base, frozen = y.tolist(), [0.0] * len(y), [], 0
    for t, value in enumerate(values):
        if len(base) >= min_samples:
            m = median(base)
            mad = median([abs(v - m) for v in base])
            score[t] = (value - m) / max(1.4826022185056018 * mad, floor)
        if freeze > 0 and abs(score[t]) > freeze and frozen < window:
            frozen += 1
            continue
        if abs(score[t]) <= freeze or freeze <= 0:
            frozen = 0
        base.append(value)
        if len(base) > window:
            base.pop(0)
    return np.array(score)

def seasonal_score(y, period, cycles=3, floor=1e-9):
    residual = np.array([y[t] - median([y[t - k * period] for k in range(1, cycles + 1) if t - k * period >= 0]) for t in range(period, len(y))])
    return np.concatenate([np.zeros(period), robust_z(residual, period, min(10, period), floor)])

def cusum(y, target, sigma, slack=0.5, limit=0.0):
    up, down, out = 0.0, 0.0, []
    for value in y.tolist():
        z = (value - target) / sigma
        up, down = max(0.0, up + z - slack), max(0.0, down - z - slack)
        if limit > 0:
            up, down = min(up, limit), min(down, limit)
        out.append(up if up >= down else -down)
    return np.array(out)

def hysteresis(score, enter, leave, min_enter=1, min_exit=1):
    events, active, above, below, start, end = [], False, 0, 0, 0, 0
    for i, value in enumerate(score.tolist()):
        size = abs(value)
        if not active:
            if size >= enter:
                if above == 0:
                    candidate = i
                above += 1
                if above >= min_enter:
                    active, start, end, below = True, candidate, i, 0
            else:
                above = 0
        elif size >= leave:
            end, below = i, 0
        else:
            below += 1
            if below >= min_exit:
                events.append((start, end))
                active, above = False, 0
    if active:
        events.append((start, end))
    return events

def evaluate(found, truth, tolerance=0):
    def overlap(a, b):
        return a[0] <= b[1] + tolerance and a[1] >= b[0] - tolerance
    precision = sum(any(overlap(d, t) for t in truth) for d in found) / len(found) if found else 1.0
    recall = sum(any(overlap(d, t) for d in found) for t in truth) / len(truth) if truth else 1.0
    return precision, recall

y, fault, t = column('sensor.csv', 1), column('sensor.csv', 2), np.arange(600)
score = rolling_z(y, 60)
plt.figure(figsize=(9, 6))
plt.subplot(2, 1, 1); plt.plot(t, y, color=BLUE); dots(t, y, fault, 'truth'); plt.legend(loc='upper left')
plt.subplot(2, 1, 2); plt.plot(t, score, color=BLUE); plt.plot(t, np.full(600, 4.0), '--', color=GRAY); plt.plot(t, np.full(600, -4.0), '--', color=GRAY); plt.title('score'); plt.xlabel('t')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
flagged = [i for i in range(600) if abs(score[i]) > 4]
print('flagged samples: ' + ' '.join(str(i) for i in flagged))
print(f'scores of the pair 170, 171: {score[170]:.1f}, {score[171]:.1f}')
print(f'plateau: first sample {score[400]:.1f}, tenth {score[409]:.1f}, last {score[449]:.1f}')
print(f'spike at 520, after the plateau entered the window: {score[520]:.1f}')
```

```text
flagged samples: 80 170 171 300 400 401 402 403 520
scores of the pair 170, 171: -6.8, -4.2
plateau: first sample 6.4, tenth 2.1, last 0.9
spike at 520, after the plateau entered the window: 6.2
```

## Check

The score is causal: computed on the first 300 samples only, it does not change.

```python
check(np.allclose(rolling_z(y[:300], 60), score[:300]), 'causal')
print('causal')
```

```text
causal
```

### Answer

The anomalies enter the baseline. The window of 60 finds the isolated spikes but only the first four samples of the plateau of 50: by the tenth the score is 2.1 and at the end 0.9. In the pair at 170, 171 the second scores lower (−4.2 against −6.8) because the first already widened the window.

## Limits

Assumes a roughly normal and locally stable signal. Trends inflate the standard deviation; seasons need 9.4.

## Exercises

1. What is the effect of a very short window?
2. Why exclude the present value from the window?

### Solutions

1. Noisy estimates of mean and spread, many false alarms.
2. It would pull the mean towards itself and inflate the spread.

## Summary

- Simple, adaptive, causal.
- Anomalies poison its own baseline.
