# 9.9 A production line: three faults, three tools

**Question.** A jam, a worn bearing, overheating. Can one detector find all three?

**You need:** 9.3, 9.5, 9.6. **You get:** choosing the detector to match the fault.

## The idea

Rarely. Each fault has its own shape, and the detector follows the shape:

| Fault | Shape | Tool |
|---|---|---|
| jam | sudden peak of the motor current | robust z-score (9.3) |
| worn bearing | slow small rise of vibration | CUSUM (9.5) |
| overheating | temperature above a physical limit | threshold with hysteresis (9.6) |

The third is not statistics at all, and that is right: when the physics gives a limit, use it. A **stopped** motor is a known state, not an anomaly: its samples are replaced by the nominal value before scoring.

The scenario is the production line of [SignalLab](https://github.com/marcoparenzan/SignalLab), reduced to one hour of **simulated** data.

## The picture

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

current, vibration, temperature = column('line.csv', 1), column('line.csv', 2), column('line.csv', 3)
running, fault, t = column('line.csv', 4), column('line.csv', 7), np.arange(3600)
plt.figure(figsize=(9, 8))
for i, (v, color, title) in enumerate(((current, BLUE, 'motor current, A'), (vibration, GREEN, 'vibration'), (temperature, ORANGE, 'temperature, °C'))):
    plt.subplot(3, 1, i + 1); plt.plot(t, v, color=color, linewidth=0.8); plt.title(title)
plt.xlabel('second')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
load = np.where(running == 0, 12.0, current)
level = np.where(running == 0, 2.0, vibration)
jam = hysteresis(robust_z(load, 300, 60, 0.2, 6.0), 7, 3.5, 2, 4)
bearing = hysteresis(cusum(level, 2.0, 0.12, 1.5, 60.0), 25, 5, 3, 6)
heat = hysteresis(np.maximum(0, temperature - 60) / 3, 5, 10 / 3, 3, 6)
for name, events, kind in (('jam', jam, 1), ('bearing', bearing, 2), ('overheating', heat, 3)):
    truth = runs(fault == kind)
    p, r = evaluate(events, truth, 5)
    print(f'{name:<12} truth {show(truth):<22} alarms {show(events):<22} precision {100 * p:.0f} % recall {100 * r:.0f} %')
```

```text
jam          truth 900-914 2400-2414      alarms 900-914 2400-2414      precision 100 % recall 100 %
bearing      truth 1400-2099              alarms 1633-2136              precision 100 % recall 100 %
overheating  truth 2750-3249              alarms 2981-3188              precision 100 % recall 100 %
```

## Check

The wrong tool: a robust z-score on the vibration.

```python
wrong = hysteresis(robust_z(level, 300, 60, 0.05, 6.0), 7, 3.5, 2, 4)
p, r = evaluate(wrong, runs(fault == 2), 5)
print(f'z-score on the vibration: {len(wrong)} alarms, recall of the wear {100 * r:.0f} %')
check(len(bearing) == 1 and len(jam) == 2 and len(heat) == 1, 'one alarm per fault')
```

```text
z-score on the vibration: 0 alarms, recall of the wear 0 %
```

### Answer

Not one detector for all. Robust z on the load finds both jams exactly; CUSUM finds the wear, late by 233 s; the limit on temperature raises one alarm for the overheating. A z-score on the vibration raises **no** alarm at all: a slow rise is absorbed by its own baseline.

## Limits

The data are simulated by us, with faults of the shape the detectors expect: the results prove that the chain works, not that it will work on a real line. Parameters were chosen with the truth in sight.

## Exercises

1. A sensor that freezes on one value: which detector would see it?
2. Why is the stopped motor not an anomaly?

### Solutions

1. None of the three. A check for zero variance over a window is needed.
2. It is a known state of the machine, reported by the machine itself.

## Summary

- Match the detector to the shape of the fault.
- Use physical limits and known states.
