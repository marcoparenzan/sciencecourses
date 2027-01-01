# 9.3 Median, MAD and a frozen baseline

**Question.** How to measure "normal" with values that include the abnormal?

**You need:** 9.2. **You get:** a detector that anomalies cannot easily poison.

## The idea

Replace mean and standard deviation by the **median** and the **median absolute deviation**:

$$s_t = \frac{y_t - \mathrm{med}}{1.4826\cdot \mathrm{MAD}}, \qquad \mathrm{MAD} = \mathrm{med}\,|y_i - \mathrm{med}| \tag{1}$$

The factor makes the scale equal to the standard deviation for normal data. Up to **half** of the window can be anything without moving the estimate much.

Two more guards, both used in SignalLab. A **floor** on the scale, so that a flat signal does not give enormous scores for tiny changes. And a **frozen baseline**: samples scoring above a limit do not enter the window, so a long fault does not become normal. If it lasts a whole window, it is accepted as a new level.

## The picture

Same window and threshold as 9.2, without and with freezing above 4.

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
plain = robust_z(y, 60, 20, 0.3)
frozen = robust_z(y, 60, 20, 0.3, 4.0)
plt.figure(figsize=(9, 6))
for i, (v, color, title) in enumerate(((plain, BLUE, 'median and MAD'), (frozen, GREEN, 'with a frozen baseline'))):
    plt.subplot(2, 1, i + 1); plt.plot(t, v, color=color); plt.plot(t, np.full(600, 4.0), '--', color=GRAY); plt.plot(t, np.full(600, -4.0), '--', color=GRAY); plt.title(title)
plt.xlabel('t')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
for name, s in (('rolling z', rolling_z(y, 60)), ('median/MAD', plain), ('frozen', frozen)):
    hit = sum(1 for i in range(600) if fault[i] != 0 and abs(s[i]) > 4)
    false_ = sum(1 for i in range(600) if fault[i] == 0 and abs(s[i]) > 4)
    print(f'{name:<11} anomalous samples flagged {hit:2} of {int(np.sum(fault != 0))}, false flags {false_}')
```

```text
rolling z   anomalous samples flagged  9 of 55, false flags 0
median/MAD  anomalous samples flagged 23 of 55, false flags 0
frozen      anomalous samples flagged 55 of 55, false flags 17
```

## Check

Robustness: one absurd value moves the mean of a window a lot, the median almost not at all. In `Decimal64`.

```python
window = y[200:261]
dirty = window.copy()
dirty[0] = 1000
print(f'mean moves {dirty.mean() - window.mean():.2f}, median moves {np.median(dirty) - np.median(window):.2f}')
check(abs(np.median(dirty) - np.median(window)) < 0.5, 'median is robust')
```

```text
mean moves 16.06, median moves 0.00
```

### Answer

With statistics that ignore extremes, and by not learning from what was flagged. Of the 55 anomalous samples the rolling z-score flags 9, median and MAD 23, the frozen baseline all 55. The price in this run: 17 normal samples flagged too, because a baseline that stops updating falls behind the slow movement of the signal.

## Limits

The frozen baseline can lock out a real change of level for a whole window. A drifting signal makes the median lag behind, and a freeze can then feed itself. The floor is a choice in the units of the signal.

## Exercises

1. Where does 1.4826 come from?
2. What is the MAD of a window where more than half the values are equal?

### Solutions

1. For normal data MAD $\approx0.6745\,\sigma$, and $1/0.6745=1.4826$.
2. Zero: hence the floor.

## Summary

- Median and MAD resist anomalies.
- Do not learn from what you flagged.
