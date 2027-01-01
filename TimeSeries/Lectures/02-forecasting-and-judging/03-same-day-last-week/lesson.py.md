# 2.3 The same day last week

**Question.** How do we know that the season is seven days and not five or ten?

**You need:** 2.1. **You get:** the seasonal naive forecast and a way to find the season length.

## The idea

With a season of length $m$ the natural reference repeats the last cycle:

$$\hat y_{T+h} = y_{T+h-m\lceil h/m \rceil} \tag{1}$$

It assumes only that the pattern repeats. Any method claiming to understand a seasonal series must beat it.

The period usually comes from knowledge of what is measured: 7 for daily data shaped by the working week, 24 for hourly data, 12 for monthly. When in doubt, ask the data: try every $m$ and see which one forecasts best. Lag-$m$ autocorrelation (part 3) answers the same question in another way.

A warning on $\hat y = y_{t-m}$: its error is $y_t - y_{t-m}$, which contains **two** noise terms, today's and last cycle's. Averaging several cycles halves that, at the price of adapting later.

## The picture

The **simulated** daily energy use of lesson 2.7: one week against the week before.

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

y = column('energy.csv', 1)
plt.figure(figsize=(9, 4.2))
plt.plot(np.arange(7), y[-14:-7], 'o-', color=GRAY, linewidth=2, label='week before')
plt.plot(np.arange(7), y[-7:], 'o-', color=BLUE, linewidth=2, label='last week')
plt.xlabel('day of the week (0 = Monday)'); plt.ylabel('kWh'); plt.legend(loc='lower left')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

The mean absolute error of repeating the value $m$ days before, for every $m$ up to 28.

```python
def repeat_error(v, m):
    return np.mean(np.abs(v[28:] - v[28 - m:len(v) - m]))

periods = np.arange(1, 29)
error = np.array([repeat_error(y, int(m)) for m in periods])
plt.figure(figsize=(9, 4.2)); plt.bar(periods, error, width=0.6, color=BLUE); plt.xlabel('season length m tried'); plt.ylabel('MAE, kWh')
plt.show()
for m in (1, 6, 7, 14, 28):
    print(f'm = {m:2}: MAE {error[m - 1]:.1f}')
```

![Figure 2](lesson.py_images/cell-006-1.png)

```text
m =  1: MAE 48.2
m =  6: MAE 52.5
m =  7: MAE 17.0
m = 14: MAE 18.2
m = 28: MAE 23.2
```

## Check

The library forecast one step ahead is the same rule.

```python
next_value = y[:-1][-7:][0]
print(f'forecast {next_value:.1f}, value seven days before {y[-8]:.1f}')
check(next_value == y[-8], 'same value')
```

```text
forecast 531.0, value seven days before 531.0
```

### Answer

We try them all. One day back costs 48.2 kWh, six days 52.5, seven days 17.0. Multiples of 7 are nearly as good. The data say seven.

## Limits

One fixed period only. Daily data also have a yearly wave, which this rule follows with a week of delay and no understanding. Holidays move around the calendar and break the pattern.

## Exercises

1. Why are $m=14$ and $m=28$ almost as good as 7 and not better?
2. Forecast with the average of the last four same weekdays. Is the error lower?

### Solutions

```python
four = (y[21:-7] + y[14:-14] + y[7:-21] + y[:-28]) / 4
print(f'average of four weeks: MAE {np.mean(np.abs(y[28:] - four)):.1f}')
```

```text
average of four weeks: MAE 16.4
```

1. They also match the weekday, so they are good; but they copy a value two or four weeks old, and the yearly wave has moved in the meantime: 18.2 and 23.2 against 17.0.
2. Yes, slightly: 16.4 against 17.0. The noise of four days averages out, and the price is a pattern that is on average older.

## Summary

- Seasonal naive repeats the last cycle.
- The season length can be read from the errors.
- Averaging cycles trades speed for less noise.
