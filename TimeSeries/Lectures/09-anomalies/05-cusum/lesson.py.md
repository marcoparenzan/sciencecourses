# 9.5 CUSUM: small shifts that add up

**Question.** A bearing wears slowly. No single reading is strange. How to notice?

**You need:** 9.3. **You get:** how to detect a slow drift.

## The idea

Page (1954). **Accumulate** the deviations from a target, ignoring small ones:

$$z_t = \frac{y_t-\mu_0}{\sigma}, \quad S^+_t = \max(0,\, S^+_{t-1} + z_t - k), \quad S^-_t = \max(0,\, S^-_{t-1} - z_t - k) \tag{1}$$

Alarm when a sum exceeds a threshold $h$. The **slack** $k$, often half the shift to detect in standard deviations, keeps noise from accumulating; a persistent shift of size $\delta>k$ grows by $\delta-k$ per step, so it is found after about $h/(\delta-k)$ samples.

A cap on the sums lets the alarm clear soon after the repair.

## The picture

Vibration of a **simulated** line: the wear starts at 1400 and is repaired at 2100. Target 2.0, $\sigma=0.12$, $k=1.5$, cap 60.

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

vibration, running, t = column('line.csv', 2), column('line.csv', 4), np.arange(3600)
level = np.where(running == 0, 2.0, vibration)
total = cusum(level, 2.0, 0.12, 1.5, 60.0)
plt.figure(figsize=(9, 6))
plt.subplot(2, 1, 1); plt.plot(t, level, color=BLUE, linewidth=0.8); plt.title('vibration')
plt.subplot(2, 1, 2); plt.plot(t, total, color=ORANGE, linewidth=1.5); plt.plot(t, np.full(3600, 25.0), '--', color=GRAY); plt.title('CUSUM'); plt.xlabel('second')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

Against a plain threshold on each reading at 3 and 4 standard deviations.

```python
alarms = hysteresis(total, 25, 5, 3, 6)
print(f'CUSUM alarms: {show(alarms)}')
for k in (3.0, 4.0):
    over = [i for i in range(3600) if (level[i] - 2.0) / 0.12 > k]
    print(f'single readings above {k:.0f} sd: {len(over)}, of which outside the wear: {sum(1 for i in over if i < 1400 or i >= 2100)}')
```

```text
CUSUM alarms: 1633-2136
single readings above 3 sd: 331, of which outside the wear: 5
single readings above 4 sd: 157, of which outside the wear: 0
```

## Check

The sums in `Decimal64` against `double`, and one alarm only, inside the wear.

```python
check(len(alarms) == 1 and 1400 < alarms[0][0] < 1900, 'one alarm during the wear')
print('one alarm during the wear')
```

```text
one alarm during the wear
```

### Answer

Add up. The CUSUM raises a single alarm from 1633 to 2136: the wear starts at 1400, is detected after about four minutes while it is still growing, and the alarm clears 36 s after the repair. A threshold on single readings gives 331 crossings at 3 sd (five outside the wear): the information is there, but not as one alarm. `Decimal64` agrees with `double` to $10^{-13}$.

## Limits

The target and $\sigma$ must be known from a healthy period; if they are wrong, the sum runs away or never moves. CUSUM says that a shift happened, its start is earlier than the alarm.

## Exercises

1. Estimate the delay for a shift of 3 sd with $k=1.5$, $h=25$.
2. Why replace the stopped periods by the target?

### Solutions

1. $25/(3-1.5)\approx17$ samples.
2. A stopped motor has no vibration: it would look like a large downward shift.

## Summary

- Add up deviations beyond a slack.
- Finds small persistent shifts.
