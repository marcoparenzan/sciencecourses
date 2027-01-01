# 9.10 From alarms to KPIs: downtime and OEE

**Question.** Three alarms in an hour. What did they cost?

**You need:** 9.9, 1.9. **You get:** the number the plant manager reads.

## The idea

An alarm is a means; the question of 1.9 is the end. For a machine the usual indicator is the **Overall Equipment Effectiveness**:

$$\mathrm{OEE} = \underbrace{\frac{\text{run time}}{\text{planned time}}}_{\text{availability}} \times \underbrace{\frac{\text{pieces made}}{\text{ideal rate}\times\text{run time}}}_{\text{performance}} \times \underbrace{\frac{\text{good pieces}}{\text{pieces made}}}_{\text{quality}} \tag{1}$$

The product equals good pieces divided by what an ideal machine would have made in the planned time. Each factor points to a different action: stops, slowness, scrap.

Alarms then **explain** the losses: how much of each is due to which fault.

## The picture

Good pieces accumulated, against the ideal line of one per second.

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

running, pieces, good, fault, t = column('line.csv', 4), column('line.csv', 5), column('line.csv', 6), column('line.csv', 7), np.arange(3600)
plt.figure(figsize=(9, 4.5)); plt.plot(t, t + 1, '--', color=GRAY, label='ideal'); plt.plot(t, np.cumsum(good), color=BLUE, linewidth=2, label='good pieces'); plt.legend(loc='upper left'); plt.xlabel('second')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

Decimal types suit indicators that end up in reports.

```python
run, made, ok = running.sum(), pieces.sum(), good.sum()
a, p, q = run / 3600, made / run, ok / made
print(f'availability {100 * a:.1f} %  performance {100 * p:.1f} %  quality {100 * q:.1f} %  OEE {100 * a * p * q:.1f} %')
check(abs(a * p * q - ok / 3600) < 1e-9, 'product = good / ideal')
stop = 1 - running
print(f'pieces lost: stops {stop.sum():.0f}, reduced speed {np.sum(running * (1 - pieces)):.0f}, scrap {made - ok:.0f}')
```

```text
availability 91.7 %  performance 97.0 %  quality 98.3 %  OEE 87.4 %
pieces lost: stops 300, reduced speed 100, scrap 54
```

## Check

Split the losses by the fault that was present, or that preceded a stop.

```python
lost = 1 - good
jam = lost[900:1095].sum() + lost[2400:2535].sum()
wear, heat, total = lost[1400:2100].sum(), lost[2750:3250].sum(), lost.sum()
print(f'lost {total:.0f} good pieces: jams {jam:.0f}, worn bearing {wear:.0f}, overheating {heat:.0f}, other {total - jam - wear - heat:.0f}')
check(jam > wear and jam > heat, 'jams cost most')
```

```text
lost 454 good pieces: jams 330, worn bearing 76, overheating 27, other 21
```

### Answer

454 pieces. Availability 91.7 %, performance 97.0 %, quality 98.3 %, OEE 87.4 % (the same in `double` and `Decimal64`). Jams account for 330 of the lost pieces, the worn bearing for 76, overheating for 27: the jams are the first thing to fix, although the bearing was the hardest fault to detect.

## Limits

Here the fault intervals are the true ones; in a plant they come from the detectors and from people. Definitions of planned time and ideal rate vary and change the number a lot: state them with it.

## Exercises

1. Which factor does a preventive replacement of the bearing improve?
2. Is an OEE of 85 % good?

### Solutions

1. Performance.
2. It depends on the process and on the definitions; compare with the same machine over time.

## Summary

- Availability, performance, quality.
- Translate alarms into lost pieces.
