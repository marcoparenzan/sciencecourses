# 9.7 Precision and recall of events

**Question.** Is threshold 3 better than 4?

**You need:** 9.6. **You get:** how to say whether a detector is good.

## The idea

With a known truth, count **events**, not samples:

$$\text{precision} = \frac{\text{alarms that match a real fault}}{\text{alarms}}, \qquad \text{recall} = \frac{\text{real faults found}}{\text{real faults}} \tag{1}$$

An alarm matches a fault if they overlap, within a tolerance. Counting samples would reward long faults and punish a correct alarm that closes early.

Raising the threshold trades recall for precision. Which matters more is a question about **costs**: a missed fire against an unneeded inspection. A single number such as $F_1 = 2PR/(P+R)$ hides that choice.

## The picture

Precision and recall of the frozen median detector for thresholds from 2 to 8.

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
truth = runs(fault)
score = robust_z(y, 60, 20, 0.3, 4.0)
thresholds = 2 + np.arange(25) * 0.25
results = [evaluate(hysteresis(score, k, k / 2, 1, 3), truth, 2) for k in thresholds]
plt.figure(figsize=(9, 4.2)); plt.plot(thresholds, np.array([r[0] for r in results]), color=BLUE, linewidth=2, label='precision'); plt.plot(thresholds, np.array([r[1] for r in results]), color=ORANGE, linewidth=2, label='recall')
plt.legend(loc='lower right'); plt.xlabel('enter threshold'); plt.ylim(0, 1.05)
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
print(f'{len(truth)} real faults: {show(truth)}')
for k in (2.0, 3.0, 4.0, 6.0):
    p, r = evaluate(hysteresis(score, k, k / 2, 1, 3), truth, 2)
    print(f'enter {k:.0f}: precision {100 * p:.0f} %, recall {100 * r:.0f} %')
```

```text
5 real faults: 80-80 170-171 300-300 400-449 520-520
enter 2: precision 28 %, recall 100 %
enter 3: precision 62 %, recall 100 %
enter 4: precision 100 %, recall 100 %
enter 6: precision 100 %, recall 80 %
```

## Check

The conventions at the edges: no alarms gives precision 1 and recall 0.

```python
p, r = evaluate([], truth)
check(p == 1 and r == 0, 'silence is precise and useless')
print(f'no alarms: precision {100 * p:.0f} %, recall {100 * r:.0f} %')
```

```text
no alarms: precision 100 %, recall 0 %
```

### Answer

It depends on the costs. At threshold 2 every fault is found but only 28 % of the alarms are real; at 3, 62 %; at 4 both figures are 100 % on this data; at 6 precision stays 100 % and one fault in five is lost.

## Limits

The truth here is invented with the data. In a plant it comes from maintenance logs, which are incomplete and imprecise in time. A threshold tuned on the same faults it is judged on will disappoint on new ones (2.8).

## Exercises

1. How can a detector reach 100 % recall trivially?
2. Why a tolerance?

### Solutions

1. One alarm covering the whole series.
2. Detection and truth rarely start and end on the same sample.

## Summary

- Judge alarms as events.
- The threshold is a choice about costs.
