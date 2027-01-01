# 1.10 Time stamps, regular and irregular sampling

**Question.** The methods say $t = 1, 2, 3$. The file says `2026-10-25T01:00:00Z`. What could go wrong?

**You need:** 1.1. **You get:** what "time" means in a file.

## The idea

A time stamp is a point in time written down. Three rules avoid most trouble:

- **store UTC** (the `Z`), show local time only to people: local clocks jump for daylight saving, so one local hour is missing in spring and one is repeated in autumn;
- a **regular** series has a constant step $\Delta t = t_i - t_{i-1}$; check it, do not assume it;
- an **irregular** series (events, sensors that report on change) needs methods that use $\Delta t$, or resampling first (1.12).

Lags in formulas count **samples**. "Lag 24" means a day only if every sample is one hour and none is missing.

## The picture

The differences between consecutive stamps of a **simulated** hourly meter that skips and repeats.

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

def texts(file, index):
    with open(file) as f:
        return [line.split(',')[index] for line in f.read().split()[1:]]

stamps = texts('stamps.csv', 0)
value = column('stamps.csv', 1)

def minutes(s):
    """Minutes from the start of the month, for a stamp like 2026-10-23T07:00:00Z."""
    return (int(s[8:10]) * 24 + int(s[11:13])) * 60 + int(s[14:16])

step = np.array([minutes(stamps[i]) - minutes(stamps[i - 1]) for i in range(1, len(stamps))])
plt.figure(figsize=(9, 4.2)); plt.plot(np.arange(1, len(stamps)), step, 'o-', color=BLUE, markersize=3); plt.xlabel('row'); plt.ylabel('minutes since the row before')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
print(f'{len(stamps)} rows from {stamps[0]} to {stamps[-1]}')
print(f'expected rows on an hourly grid: {(minutes(stamps[-1]) - minutes(stamps[0])) // 60 + 1}')
for i in range(1, len(stamps)):
    if step[i - 1] != 60:
        print(f'row {i}: step of {step[i - 1]} minutes, at {stamps[i][8:10]} {stamps[i][11:16]}')
```

```text
118 rows from 2026-10-23T00:00:00Z to 2026-10-27T23:00:00Z
expected rows on an hourly grid: 120
row 30: step of 120 minutes, at 24 07:00
row 50: step of 0 minutes, at 25 02:00
row 71: step of 180 minutes, at 26 01:00
```

## Check

Remove repeated stamps, keeping the first; what remains on the hourly grid is the missing hours.

```python
unique = sorted(set(stamps))
missing = (minutes(unique[-1]) - minutes(unique[0])) // 60 + 1 - len(unique)
print(f'duplicates {len(stamps) - len(unique)}, missing hours {missing}')
check(all(b > a for a, b in zip(unique, unique[1:])), 'strictly increasing')
```

```text
duplicates 1, missing hours 3
```

### Answer

Gaps and repeats. The file has 118 rows where an hourly grid needs 120: one row is delivered twice and three hours are missing, visible as steps of 120, 0 and 180 minutes. Counting rows as hours would shift everything after them.

## Limits

The Python twin reads the parts of the text, which works inside one month only; real code should use a date type. Clocks drift and devices are sometimes set wrongly; a stamp may mark the start or the end of the interval it measures. Ask which.

## Exercises

1. How many hours has a day when clocks go forward, in local time?
2. Two rows with the same stamp and different values: what would you do?

### Solutions

1. 23.
2. Find out why; keep a documented rule, such as the latest received, and log it.

## Summary

- UTC inside, local outside.
- Verify the step before counting lags.
