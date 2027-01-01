# 9.11 A photovoltaic plant, end to end

**Question.** Clouds make the current jump all day. How to see a fault behind them?

**You need:** 9.3, 9.6, 9.7, 8.8. **You get:** from physics to alarms to lost energy.

## The idea

Do not look at the current: look at the current **compared with what the sun should give**. A panel model is a regression on an external variable (8.8):

$$\hat I_t = 0.04\,G_t\cdot 0.97, \qquad r_t = I_t - \hat I_t \tag{1}$$

with $G_t$ the measured irradiance. Clouds move $I$ and $\hat I$ together and vanish from $r$. What remains is noise, unless something is wrong:

- **arcing** at a connector: erratic drops;
- one **string of four lost**: the current falls by a quarter.

Then score $r$ with median and MAD and a frozen baseline, and make events with hysteresis. This is the chain of [SignalLab](https://github.com/marcoparenzan/SignalLab) on three **simulated** days.

## The picture

The current, and the residual.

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

irradiance, current, fault = column('pv.csv', 1), column('pv.csv', 2), column('pv.csv', 3)
hours = np.arange(2160) / 60
residual = current - 0.04 * irradiance * 0.97
plt.figure(figsize=(9, 6))
plt.subplot(2, 1, 1); plt.plot(hours, current, color=BLUE, linewidth=0.8); dots(hours, current, fault, 'true faults'); plt.legend(loc='upper left'); plt.title('DC current, A')
plt.subplot(2, 1, 2); plt.plot(hours, residual, color=GRAY, linewidth=0.8); dots(hours, residual, fault, 'true faults'); plt.title('current minus model'); plt.xlabel('hour of daylight, three days')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

The parameters of SignalLab: window 120, at least 30 samples, floor 0.2 A, freeze above 6; enter 7, leave 3.5, clear after 4.

```python
truth = runs(fault)

def detect(signal):
    return hysteresis(robust_z(signal, 120, 30, 0.2, 6.0), 7, 3.5, 1, 4)

on_residual, on_current = detect(residual), detect(current)
for name, alarms in (('residual', on_residual), ('raw current', on_current)):
    p, r = evaluate(alarms, truth, 3)
    print(f'{name:<12} {len(alarms):3} alarms, precision {100 * p:.0f} %, recall {100 * r:.0f} %')
print(f'truth:  {show(truth)}\nalarms: {show(on_residual)}')
```

```text
residual       4 alarms, precision 100 %, recall 100 %
raw current    0 alarms, precision 100 %, recall 0 %
truth:  1020-1064 1820-1909
alarms: 1022-1024 1032-1042 1047-1063 1820-1909
```

## Check

The KPI: energy lost, as the integral of the shortfall during the alarms, at a nominal 600 V.

```python
lost = sum(np.sum(np.maximum(0, -residual[a:b + 1])) for a, b in on_residual) * 600 / 60 / 1000
real = np.sum(np.maximum(0, -residual[fault != 0])) * 600 / 60 / 1000
print(f'lost in the alarms {lost:.1f} kWh, during the true faults {real:.1f} kWh, produced {current.sum() * 600 / 60 / 1000:.0f} kWh')
check(evaluate(on_residual, truth, 3)[1] == 1, 'both faults found')
```

```text
lost in the alarms 8.3 kWh, during the true faults 8.3 kWh, produced 474 kWh
```

### Answer

Subtract what the sun explains. On the raw current the detector raises **no** alarm; on the residual it finds both faults without false ones. The arcing appears as three alarms (1022-1024, 1032-1042, 1047-1063) for one fault, the lost string as one. The shortfall during the alarms is 8.3 kWh out of 474 kWh produced.

## Limits

The panel model has its true coefficient, because we wrote the simulator: a real one is estimated, and drifts with temperature and dirt. A fault present from the first day would be learnt as normal by any baseline.

## Exercises

1. Why would dirt on the panels escape this detector?
2. What would you show the technician together with the alarm?

### Solutions

1. Dirt grows slowly and the baseline adapts to it; the model has to be checked against a clean reference.
2. Time, residual, irradiance, the lost power, and what is usual for that kind of shape.

## Summary

- Remove what is explained, score what is left.
- Physics + robust statistics + hysteresis + a KPI.
