# 9.6 Hysteresis: one fault, one alarm

**Question.** The score hovers around the threshold and the operator gets fifty alarms. What to change?

**You need:** 9.3. **You get:** two thresholds and a minimum duration.

## The idea

Use **two thresholds** and a memory, as a thermostat does:

- raise the alarm after $n_{in}$ consecutive samples at or above **enter**;
- clear it after $n_{out}$ consecutive samples below **exit**, with exit < enter. $\tag{1}$

Between the two nothing changes. The result is a list of **events** with a start, an end and a peak, instead of a stream of flags. It is the events that people act on and that can be counted.

The price is delay: a larger $n_{in}$ means fewer false alarms and later ones.

## The picture

Temperature of the line. The score is the excess above 60 °C divided by 3: entering at 5 means above 75 °C, leaving at 3.33 means below 70 °C.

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

temperature, t = column('line.csv', 3), np.arange(3600)
excess = np.maximum(0, temperature - 60) / 3
x = t[2700:3300]
plt.figure(figsize=(9, 4.5)); plt.plot(x, temperature[2700:3300], color=BLUE)
plt.plot(x, np.full(600, 75.0), '--', color=ORANGE, label='enter'); plt.plot(x, np.full(600, 70.0), '--', color=GREEN, label='exit')
plt.legend(loc='upper left'); plt.xlabel('second'); plt.ylabel('°C')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

One threshold against two.

```python
for name, leave, n_in, n_out in (('one threshold', 5.0, 1, 1), ('two thresholds', 10 / 3, 1, 1), ('with durations', 10 / 3, 3, 6)):
    events = hysteresis(excess, 5, leave, n_in, n_out)
    print(f'{name:<15} {len(events):2} alarms: {show(events[:8])}' + (' ...' if len(events) > 8 else ''))
```

```text
one threshold   26 alarms: 2906-2906 2910-2910 2919-2919 2929-2929 2933-2934 2940-2941 2948-2948 2951-2952 ...
two thresholds   1 alarms: 2906-3184
with durations   1 alarms: 2981-3188
```

## Check

The trigger also works one sample at a time, as on a live stream, with the same result. In `float`.

```python
events = hysteresis(excess, 5, 10 / 3, 3, 6)
for a, b in events:
    peak = a + np.argmax(excess[a:b + 1])
    print(f'alarm {a}-{b}, peak {temperature[peak]:.1f} degrees at {peak}')
check(len(events) == 1, 'one alarm')
```

```text
alarm 2981-3188, peak 81.5 degrees at 3116
```

### Answer

Two thresholds. With a single one at 75 °C the hovering temperature produces **26** alarms; leaving at 70 °C gives one, from 2906 to 3184. Asking for three samples to enter and six to leave also gives one, but starts at 2981, when the temperature is firmly above the limit: fewer doubts, a later warning.

## Limits

Thresholds, and above all durations, depend on the process and on the cost of being late. A score that drifts slowly between the two thresholds keeps an alarm open for a long time.

## Exercises

1. What happens if exit = enter?
2. Which parameter delays the start of an alarm?

### Solutions

1. It degenerates into a single threshold and chatters.
2. The number of samples required to enter, and the enter threshold itself.

## Summary

- Enter high, leave low, ask for persistence.
- Alarms become events.
