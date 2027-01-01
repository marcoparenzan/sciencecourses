# 9.8 Anomalies from forecast errors

**Question.** We have good forecasting models. Can they detect?

**You need:** 9.3, 6.3, 7.7. **You get:** the model as a detector.

## The idea

Yes: the one-step **innovations** of a well fitted model are white noise when all is normal (7.7), so

$$s_t = \frac{y_t - \hat y_{t|t-1}}{\sqrt{S_t}} \tag{1}$$

is a standard score, with $S_t$ given by the filter (6.3). The model handles trends, memory and seasons; the score only looks at what is left.

One precaution: an anomalous value must **not update** the state, or the model chases the fault. With the Kalman filter this is easy: treat it as missing (6.6), predict, and wait. The variance then grows, which in time lets a true new level back in.

## The picture

A local level filter on the sensor, which gates out measurements more than 4 standard deviations away.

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
level, p = y[0], 1.0
score, expected = np.zeros(600), np.zeros(600)
for i in range(600):
    p += 0.01
    expected[i] = level
    score[i] = (y[i] - level) / np.sqrt(p + 0.25)
    if abs(score[i]) <= 4:
        k = p / (p + 0.25)
        level += k * (y[i] - level)
        p *= 1 - k
plt.figure(figsize=(9, 6))
plt.subplot(2, 1, 1); plt.plot(t, y, color=GRAY, label='data'); plt.plot(t, expected, color=BLUE, linewidth=1.8, label='expected'); plt.legend(loc='upper left')
plt.subplot(2, 1, 2); plt.plot(t, score, color=BLUE); plt.plot(t, np.full(600, 4.0), '--', color=GRAY); plt.plot(t, np.full(600, -4.0), '--', color=GRAY); plt.title('innovation score'); plt.xlabel('t')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
truth = runs(fault)
alarms = hysteresis(score, 4, 2, 1, 3)
p_, r_ = evaluate(alarms, truth, 2)
print(f'truth:  {show(truth)}\nalarms: {show(alarms)}\nprecision {100 * p_:.0f} %, recall {100 * r_:.0f} %')
```

```text
truth:  80-80 170-171 300-300 400-449 520-520
alarms: 80-83 170-171 300-300 400-451 520-520
precision 100 %, recall 100 %
```

## Check

On the quiet samples the score should behave like a standard normal variable.

```python
quiet = [score[i] for i in range(20, 600) if fault[i] == 0 and (i < 449 or i > 480)]
sd = np.sqrt(np.mean(np.array(quiet) ** 2))
print(f'standard deviation of the score on normal samples {sd:.2f}')
check(0.6 < sd < 1.5, 'close to 1')
```

```text
standard deviation of the score on normal samples 1.03
```

### Answer

Yes. The filter finds all five faults with no false alarm, and on normal samples its score has standard deviation 1.03: a properly scaled score. The state is not updated by rejected values, so the plateau does not become the expectation.

## Limits

The variances here were chosen by hand from the noise of the sensor; estimate them on healthy data (6.7). Gating can reject a real change of regime for a long time.

## Exercises

1. Why not update with the anomalous value?
2. Where does the threshold 4 come from, and what false alarm rate does it imply for normal data?

### Solutions

1. The expectation would follow the fault and hide it.
2. From normal tails: $P(|Z|>4)\approx6\cdot10^{-5}$, about one false flag in 16,000 samples.

## Summary

- Innovations of a good model are the natural score.
- Do not let the fault teach the model.
