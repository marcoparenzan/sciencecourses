# 9.1 What you did not expect

**Question.** The value 23 is high. Is it strange?

**You need:** 2.1, 4.2, 6.3. **You get:** anomaly = large residual from a model.

## The idea

It depends on what was **expected** at that moment. An anomaly is not a large value but a large **surprise**:

$$r_t = y_t - \hat y_t \tag{1}$$

Every method of this part is the same two steps: a way to compute the expected value $\hat y_t$, and a way to decide when $r_t$ is too large, usually a score in standard deviations, $s_t = r_t/\hat\sigma$.

Two rules throughout. The score must be **causal**: it uses only the past, because an alarm is needed now. And the model of "normal" should not learn from the anomaly itself.

## The picture

A **simulated** sensor with five isolated spikes and a plateau of 50 samples (orange: the truth, which real life does not give).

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
plt.figure(figsize=(9, 4.5)); plt.plot(t, y, color=BLUE); dots(t, y, fault, 'true anomalies'); plt.legend(loc='upper left'); plt.xlabel('t')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

Three ideas of "expected": the overall mean, the last value, an exponential smoothing.

```python
def ses_fitted(v, alpha):
    level, out = v[0], []
    for value in v.tolist():
        out.append(level)
        level += alpha * (value - level)
    return np.array(out)

residuals = {'mean': y - y.mean(), 'last value': np.concatenate([[0.0], np.diff(y)]), 'smoothing': y - ses_fitted(y, 0.1)}
for name, r in residuals.items():
    sd = np.sqrt(np.mean([r[i] ** 2 for i in range(20, 600) if fault[i] == 0]))
    print(f'{name:<11} normal residual sd {sd:.2f}; spike at 300 is {abs(r[300]) / sd:.1f} sd, spike at 520 is {abs(r[520]) / sd:.1f} sd')
```

```text
mean        normal residual sd 2.26; spike at 300 is 0.5 sd, spike at 520 is 2.3 sd
last value  normal residual sd 0.85; spike at 300 is 6.2 sd, spike at 520 is 3.2 sd
smoothing   normal residual sd 0.69; spike at 300 is 7.3 sd, spike at 520 is 4.3 sd
```

## Check

The best expectation has the smallest normal residuals.

```python
sd = {k: np.sqrt(np.mean([r[i] ** 2 for i in range(20, 600) if fault[i] == 0])) for k, r in residuals.items()}
check(sd['smoothing'] < sd['mean'] and sd['smoothing'] < sd['last value'], 'smoothing expects best')
print('checked')
```

```text
checked
```

### Answer

Only compared with an expectation. Against the overall mean the spike at 300 is a mere 0.5 standard deviations, hidden inside the slow oscillation; against exponential smoothing it is 7.3. The better the expectation, the smaller the normal residuals (2.26, 0.85, 0.69) and the clearer the anomalies.

## Limits

The sd used here was computed on samples known to be normal: a luxury. The next lessons estimate the scale from the data, anomalies included.

## Exercises

1. Why can the overall mean not be used on live data?
2. Is a value that never changes an anomaly?

### Solutions

1. It uses the future.
2. It can be: a stuck sensor is surprising if noise is expected.

## Summary

- Anomaly = surprise, not size.
- Expected value + threshold on the residual.
