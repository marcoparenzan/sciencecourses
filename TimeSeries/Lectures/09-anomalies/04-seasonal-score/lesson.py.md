# 9.4 The seasonal score

**Question.** A load of 65 is normal at noon and alarming at 3 in the morning. How to tell?

**You need:** 9.3, 5.3. **You get:** anomalies in a daily pattern.

## The idea

Expect the **same phase of the previous cycles**:

$$\hat y_t = \mathrm{med}(y_{t-m},\, y_{t-2m},\, \dots,\, y_{t-cm}) \tag{1}$$

and score the residual $y_t-\hat y_t$ with median and MAD (9.3). The median over $c$ cycles means that one bad day does not spoil the expectation.

The first cycle has no expectation and scores zero. With only two previous cycles the median is their average, so an anomaly in one of them leaks half of itself into the expectation: a **ghost** can appear a day or two later.

## The picture

A **simulated** building, 96 samples a day: something stays on during the night of day 5, a plant stops at midday of day 6.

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

y, fault = column('building.csv', 1), column('building.csv', 2)
day = np.arange(672) / 96
score = seasonal_score(y, 96, 3, 1.5)
plt.figure(figsize=(9, 6))
plt.subplot(2, 1, 1); plt.plot(day, y, color=BLUE); dots(day, y, fault, 'truth'); plt.legend(loc='upper left'); plt.title('load')
plt.subplot(2, 1, 2); plt.plot(day, score, color=BLUE); plt.plot(day, np.full(672, 6.0), '--', color=GRAY); plt.plot(day, np.full(672, -6.0), '--', color=GRAY); plt.title('seasonal score'); plt.xlabel('day')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

Alarms with hysteresis 6 / 3 (lesson 9.6), and what a rolling z-score would have found.

```python
alarms = hysteresis(score, 6, 3, 2, 3)
truth = runs(fault)
print(f'truth:    {show(truth)}')
print(f'seasonal: {show(alarms)}')
precision, recall = evaluate(alarms, truth, 2)
print(f'precision {100 * precision:.0f} %, recall {100 * recall:.0f} %')
rolling = hysteresis(rolling_z(y, 96), 6, 3, 2, 3)
print('rolling z: ' + (show(rolling) if rolling else 'no alarm'))
```

```text
truth:    388-399 524-535
seasonal: 388-399 524-535
precision 100 %, recall 100 %
rolling z: 29-35
```

## Check

```python
check(recall == 1, 'both faults found')
check(np.all(score[:96] == 0), 'no score in the first day')
print('checked')
```

```text
checked
```

### Answer

Compare with the same time of the previous days. Both faults are found exactly, with precision and recall of 100 %. A rolling z-score on the same series misses both and raises one alarm at samples 29-35, the ordinary morning rise of the first day.

## Limits

Holidays and weekends are different cycles: compare like with like (a period of one week, or a calendar). The method needs some clean cycles at the start.

## Exercises

1. Why a median over cycles and not a mean?
2. What happens after a permanent change of the daily shape?

### Solutions

1. One abnormal day would shift the mean; the median ignores it.
2. Alarms for about half of the remembered cycles, then the new shape is learnt.

## Summary

- Compare with the same time in earlier cycles.
- Median over cycles; watch for ghosts.
