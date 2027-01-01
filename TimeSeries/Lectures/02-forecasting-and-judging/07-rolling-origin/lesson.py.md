# 2.7 Testing on days the model has not seen

**Question.** Which of four simple methods forecasts the next two weeks of a building's energy use best, and how much can one test period mislead?

**You need:** 1.7, 1.8, and 2.1 to 2.6. **You get:** the rolling-origin backtest, used from here on to compare methods.

## The picture

The data are **simulated**: 104 weeks of daily energy use of a building, starting on a Monday. There is a weekly pattern, a yearly wave, a slow rise and correlated noise. The file is `daily_energy.csv`.

```python
import numpy as np
import matplotlib.pyplot as plt

BLUE, ORANGE, GREEN, PURPLE, GRAY = '#2a78d6', '#eb6834', '#1b9e5a', '#8250c4', '#8c8c8c'

def check(condition, what):
    if not condition:
        raise AssertionError('check failed: ' + what)

with open('daily_energy.csv') as file:
    y = np.array([float(line.split(',')[1]) for line in file.read().split()[1:]])
day = np.arange(len(y))
plt.figure(figsize=(9, 6))
plt.subplot(2, 1, 1); plt.plot(day, y, color=GRAY, linewidth=1); plt.ylabel('kWh per day'); plt.title('two years')
plt.subplot(2, 1, 2); plt.plot(day[-56:], y[-56:], 'o-', color=GRAY, markersize=4); plt.xlabel('day'); plt.ylabel('kWh per day'); plt.title('last eight weeks')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

At the **origin** $T$ a method sees $y_1,\dots,y_T$ and nothing else. It forecasts the next $H$ days. With season length $m=7$ and $h = 1,\dots,H$:

$$\text{mean: } \hat y_{T+h} = \frac1T\sum_{t=1}^{T} y_t, \qquad \text{naive: } \hat y_{T+h} = y_T, \qquad \text{drift: } \hat y_{T+h} = y_T + h\,\frac{y_T-y_1}{T-1} \tag{1}$$

$$\text{seasonal naive: } \hat y_{T+h} = y_{T+h-m\lceil h/m\rceil} \tag{2}$$

The error of one origin is the mean absolute error over the horizon:

$$\mathrm{MAE}(T) = \frac1H\sum_{h=1}^{H}\left|y_{T+h}-\hat y_{T+h}\right| \tag{3}$$

A **rolling origin** repeats the experiment at $T = T_0,\ T_0+s,\ T_0+2s,\dots$, as long as $T+H\le n$, and averages over the $K$ origins:

$$K = \left\lfloor\frac{n-H-T_0}{s}\right\rfloor+1, \qquad \overline{\mathrm{MAE}} = \frac1K\sum_{k=0}^{K-1}\mathrm{MAE}(T_0+ks) \tag{4}$$

Here $n=728$, the first training set is one year ($T_0=364$), the horizon is two weeks ($H=14$) and the origin moves by two weeks ($s=14$).

## Compute

First the usual shortcut: keep the last two weeks aside, and measure once.

```python
def mean(past, h):
    return np.full(h, past.mean())

def naive(past, h):
    return np.full(h, past[-1])

def drift(past, h):
    return past[-1] + np.arange(1, h + 1) * (past[-1] - past[0]) / (len(past) - 1)

def seasonal_naive(past, h, m=7):
    return past[-m:][np.arange(h) % m]

def mae(actual, forecast):
    return np.mean(np.abs(actual - forecast))

methods = {'mean': (mean, GREEN), 'naive': (naive, ORANGE), 'drift': (drift, PURPLE), 'seasonal naive': (seasonal_naive, BLUE)}
H, T0 = 14, 364
last = len(y) - H
plt.figure(figsize=(9, 4.5))
plt.plot(day[-42:], y[-42:], 'o-', color=GRAY, markersize=4, label='data')
for name, (method, color) in methods.items():
    forecast = method(y[:last], H)
    plt.plot(day[last:], forecast, color=color, linewidth=2, label=name)
    print(f'{name:<15} MAE on the last {H} days: {mae(y[last:], forecast):6.1f} kWh')
plt.xlabel('day'); plt.ylabel('kWh per day'); plt.legend(loc='lower left')
plt.show()
```

![Figure 2](lesson.py_images/cell-006-1.png)

```text
mean            MAE on the last 14 days:   94.0 kWh
naive           MAE on the last 14 days:  111.3 kWh
drift           MAE on the last 14 days:  112.1 kWh
seasonal naive  MAE on the last 14 days:   23.3 kWh
```

That is one experiment. Another fortnight might have given another answer. Now the same test at every origin of the second year, with each method redone on the past of that origin.

```python
def rolling_origin(series, method, initial, horizon, step):
    origins = range(initial, len(series) - horizon + 1, step)
    forecasts = np.array([method(series[:T], horizon) for T in origins])
    actuals = np.array([series[T:T + horizon] for T in origins])
    return np.array(origins), actuals, forecasts

runs = {name: rolling_origin(y, method, T0, H, H) for name, (method, _) in methods.items()}
errors = {name: np.mean(np.abs(actual - forecast), axis=1) for name, (_, actual, forecast) in runs.items()}
smallest = np.min(np.array(list(errors.values())), axis=0)
origins = runs['naive'][0]

plt.figure(figsize=(9, 4.5))
print(f'{len(origins)} origins')
print(f"{'method':<15} {'mean MAE':>9} {'best':>7} {'worst':>7} {'wins':>5}")
for name, e in errors.items():
    print(f'{name:<15} {e.mean():9.1f} {e.min():7.1f} {e.max():7.1f} {np.sum(e == smallest):5d}')
    plt.plot(origins, e, 'o-', color=methods[name][1], linewidth=2, markersize=4, label=name)
plt.xlabel('origin T (day)'); plt.ylabel('MAE over 14 days, kWh'); plt.legend(loc='upper left')
plt.show()
```

![Figure 3](lesson.py_images/cell-008-1.png)

```text
26 origins
method           mean MAE    best   worst  wins
mean                 67.3    44.6    94.0     0
naive               114.8    94.3   142.4     0
drift               116.9    95.9   144.0     0
seasonal naive       18.7     7.2    41.0    26
```

The same forecasts, averaged by how far ahead they look instead of by origin.

```python
ahead = np.arange(1, H + 1)
plt.figure(figsize=(9, 4.5))
for name, (_, actual, forecast) in runs.items():
    plt.plot(ahead, np.mean(np.abs(actual - forecast), axis=0), 'o-', color=methods[name][1], linewidth=2, markersize=4, label=name)
plt.xlabel('days ahead h'); plt.ylabel('mean absolute error, kWh'); plt.legend(loc='upper left')
plt.show()
```

![Figure 4](lesson.py_images/cell-010-1.png)

## Check

The number of origins must be the one of equation (4), and equation (2), written out index by index, must give the same errors as the run above.

```python
K = (len(y) - H - T0) // H + 1
total = 0.0
for k in range(K):
    T = T0 + k * H
    for h in range(1, H + 1):
        total += abs(y[T + h - 1] - y[T + h - 7 * ((h + 6) // 7) - 1])   # arrays count from 0
by_hand, from_run = total / (K * H), errors['seasonal naive'].mean()
print(f'origins: {K}, seasonal naive by hand {by_hand:.3f}, from the backtest {from_run:.3f}')
check(K == len(origins), 'number of origins')
check(abs(by_hand - from_run) < 1e-9, 'same error both ways')
```

```text
origins: 26, seasonal naive by hand 18.660, from the backtest 18.660
```

### Answer

**Seasonal naive**: its mean error is 18.7 kWh, and it is the best method at all 26 origins. A single test period gives the right winner here but a poor idea of the error: 23.3 kWh on the last fortnight, while the fortnights of the year range from 7.2 to 41.0. The mean method, on that same fortnight, shows its worst result of the year (94.0 against 67.3 on average).

### Read the last figure

Naive and drift are bad five days out of seven and good on days 6, 7, 13 and 14. The reason is in the design of the test: $T_0=364$ and $s=14$ are multiples of 7, so **every origin is a Monday** and $y_T$ is always a Sunday. The naive forecast is a Sunday value, right for weekends only. A step that is a multiple of the season tests one kind of starting day and no other.

## The same backtest in other numbers

The methods and the backtest of the library are generic: the number type is a parameter. Nothing is rewritten.

```python
for dtype in (np.float32, np.float64):
    _, actual, forecast = rolling_origin(y.astype(dtype), seasonal_naive, T0, H, H)
    print(f'{actual.dtype.name:<9} seasonal naive, mean MAE {np.mean(np.abs(actual - forecast))}')
```

```text
float32   seasonal naive, mean MAE 18.659889221191406
float64   seasonal naive, mean MAE 18.65989010989011
```

The digits differ from the type's own precision onwards (lesson 1.8), far below the 0.1 kWh to which the data were recorded: for this question any of these types will do.

## Limits

- The origins are not independent experiments: their training sets overlap almost entirely. The spread of the errors shows how much results vary; it is not a confidence interval.
- A backtest is only honest if **everything** is redone on the past of each origin: scaling, filling of missing values, choice of parameters. Here is what one leak does. The "method" below is a 7-day average centred on the day it forecasts, so it reads the future.

```python
days = range(T0, T0 + K * H)
leak = np.mean([abs(y[t] - y[t - 3:t + 4].mean()) for t in days])
season_leak = np.mean([abs(y[t] - (y[t - 7] + y[min(t + 7, len(y) - 1)]) / 2) for t in days])
print(f'centred 7-day average (reads the future):           MAE {leak:.1f} kWh')
print(f'average of last week and NEXT week (reads the future): MAE {season_leak:.1f} kWh')
```

```text
centred 7-day average (reads the future):           MAE 57.4 kWh
average of last week and NEXT week (reads the future): MAE 16.4 kWh
```

The second one looks excellent and cannot exist: on the day of the forecast, next week has not happened.

## Exercises

1. Move the origin by one day ($s=1$) instead of fourteen. How many origins are there, and does the ranking change?
2. Make the horizon one day ($H=1$, $s=1$). Which method gains the most, and why?

### Solutions

```python
for horizon, step in ((14, 1), (1, 1)):
    result = []
    for name, (method, _) in methods.items():
        o, actual, forecast = rolling_origin(y, method, T0, horizon, step)
        result.append(f'{name} {np.mean(np.abs(actual - forecast)):.1f}')
    print(f'H = {horizon}, s = {step}: {len(o)} origins; ' + ', '.join(result))
```

```text
H = 14, s = 1: 351 origins; mean 66.3, naive 69.0, drift 69.5, seasonal naive 18.6
H = 1, s = 1: 364 origins; mean 67.1, naive 48.2, drift 48.2, seasonal naive 18.0
```

1. $s=1$ gives 351 origins. The order stays the same (seasonal naive, mean, naive, drift), but the naive error falls from 114.8 to 69.0 kWh, close to the 66.3 of the mean: the origins now fall on every day of the week.
2. Naive and drift gain the most, from about 69 to 48 kWh: one day ahead, the last value is a good guess on most days, and bad only across the start and the end of a weekend. The mean and the seasonal naive hardly change, because their forecasts do not depend on how recent the last value is.

## Summary

- One test period is one experiment. Rolling the origin repeats it.
- At each origin the method sees the past only, including in its preprocessing.
- Report the average **and** the spread, and keep the simple method until another one beats it on the same origins.
