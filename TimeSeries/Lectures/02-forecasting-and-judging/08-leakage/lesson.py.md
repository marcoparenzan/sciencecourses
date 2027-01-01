# 2.8 Leakage: using the future by mistake

**Question.** How can a backtest look excellent and the forecast then fail?

**You need:** 2.7. **You get:** three ways a test can lie.

## The idea

**Leakage** is any use, while making or choosing a forecast, of information that would not exist at that moment. It is rarely as crude as reading tomorrow's value. Three usual forms:

1. **A window centred** on the day being forecast (2.7).
2. **Preprocessing fitted on everything**: a mean, a scale, a value to fill gaps, computed on the whole series and then used on its past.
3. **Choosing on the test set**: try many methods, keep the one with the best test score, and report that score. The winner was partly lucky, and luck does not repeat.

The rule: at origin $T$ every number used must be computable from $y_1..y_T$. For choices, keep three stretches in time order: **train** to fit, **validation** to choose, **test** to report, once.

## The picture

A **simulated** rising series. The level "subtracted before modelling" as the past knows it, and as the whole series knows it.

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

def mae(a, f):
    return np.mean(np.abs(a - f))

def rmse(a, f):
    return np.sqrt(np.mean((a - f) ** 2))

y, t = column('driftwalk.csv', 1), np.arange(500)
past = np.array([y[0]] + [y[:i].mean() for i in range(1, 500)])
plt.figure(figsize=(9, 4.2)); plt.plot(t, y, color=GRAY, linewidth=0.7, label='data'); plt.plot(t, past, color=BLUE, linewidth=2, label='mean of the past')
plt.plot(t, np.full(500, y.mean()), '--', color=ORANGE, linewidth=2, label='mean of everything'); plt.legend(loc='upper right'); plt.xlabel('t')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

Forecast values 200 to 249 with the two levels.

```python
honest = np.mean([abs(y[i] - y[:i].mean()) for i in range(200, 250)])
leaked = np.mean([abs(y[i] - y.mean()) for i in range(200, 250)])
print(f'mean of the past:     MAE {honest:.3f}')
print(f'mean of everything:   MAE {leaked:.3f}   (knows the values still to come)')
```

```text
mean of the past:     MAE 39.101
mean of everything:   MAE 7.384   (knows the values still to come)
```

Now choosing on the test set. The series is pure noise, so "repeat the value $k$ steps back" is equally useless for every $k$: all have the same true error. We try $k=1\dots60$ on 10 test values and keep the winner.

```python
noise = column('noise.csv', 1)

def error(k, start, count):
    return np.mean(np.abs(noise[start:start + count] - noise[start - k:start + count - k]))

best = min(range(1, 61), key=lambda k: error(k, 100, 10))
average = np.mean([error(k, 100, 10) for k in range(1, 61)])
print(f'winner k = {best}: test MAE {error(best, 100, 10):.3f} (average of the 60: {average:.3f}), on 390 new values {error(best, 110, 390):.3f}')
```

```text
winner k = 50: test MAE 0.512 (average of the 60: 0.981), on 390 new values 1.110
```

## Check

The winner must look better on the data that chose it than on new data.

```python
check(error(best, 100, 10) < 0.8 * error(best, 110, 390), 'optimistic on its own test')
print('checked')
```

```text
checked
```

### Answer

By using what was not yet known. The level computed on the whole series reads the values still to come: on a rising series its MAE is 7.4, against 39.1 for the level the past allows. Choosing among 60 equally useless rules on 10 test values picks one that shows a MAE of 0.512, when their average is 0.981: on 390 new values the winner costs 1.110.

## Limits

No test proves the absence of leakage. The defence is the design: functions that receive only the past, as the rolling origin of the library does.

## Exercises

1. Missing values filled by linear interpolation: why is that leakage at the edge of the training set?
2. A competition publishes the test period in advance. What can go wrong?

### Solutions

1. Interpolation needs the value **after** the gap, which at the edge of the training set belongs to the test set.
2. Methods are tuned, knowingly or not, to that period. The published scores overstate what will happen later.

## Summary

- Use only what existed at the origin.
- Fit preprocessing on the past.
- Choose on validation, report on a test used once.
