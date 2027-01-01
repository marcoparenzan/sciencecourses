# 1.2 Four questions to ask a series

**Question.** What can we ask of a series, and what does each answer need?

**You need:** 1.1. **You get:** a map of the course.

## The idea

| Question | In words | What comes out | Where |
|---|---|---|---|
| **Forecast** | What comes next? | values for $t>n$, with a spread | parts 2, 4, 6, 7, 10 |
| **Outliers** | What does not fit? | a score for each $t$, then alarms | part 9 |
| **Correlation** | What moves with what, and how late? | a number per lag | parts 3, 8 |
| **Decomposition** | What is it made of? | trend, season, remainder | part 5 |

All four start from the same thought: split each value into what could be **expected** and what is **left**,

$$y_t = \hat y_t + e_t \tag{1}$$

A forecast is $\hat y_t$ computed from the past. An outlier is a large $e_t$. Correlation says which earlier values, of this or another series, help to build $\hat y_t$. A decomposition writes $\hat y_t$ as a sum of parts with names.

One rule separates honest from dishonest answers. A method is **causal** if its answer at $t$ uses only values up to $t$. Forecasts and live alarms must be causal. Describing the past need not be.

## The picture

20 weeks of **simulated** daily sales. One day is unusual.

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

y = column('sales.csv', 1)
day = np.arange(len(y))
plt.figure(figsize=(9, 4.2))
plt.plot(day, y, 'o-', color=GRAY, markersize=3); plt.xlabel('day'); plt.ylabel('units sold')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

One short answer to each question. The methods are explained later.

### Forecast and correlation

```python
m = 7
next_week = y[-m:]
print('next week: ' + ' '.join(f'{v:.0f}' for v in next_week))

d = np.diff(y)
c = d - d.mean()
acf = np.array([np.sum(c[k:] * c[:len(c) - k]) / np.sum(c * c) for k in range(11)])
plt.figure(figsize=(9, 4.2)); plt.bar(np.arange(11), acf, width=0.4, color=BLUE)
plt.xlabel('lag, days'); plt.ylabel('autocorrelation of the daily changes')
plt.show()
```

![Figure 2](lesson.py_images/cell-006-1.png)

```text
next week: 251 258 246 257 266 278 212
```

### Outliers

Each day is compared with the same weekday of the three weeks before.

```python
def seasonal_score(v, m, cycles=3):
    # Expected: the median of the same weekday in the last weeks. The residual is then scored
    # with median and MAD of the previous m residuals.
    residual = np.array([v[t] - np.median([v[t - k * m] for k in range(1, cycles + 1) if t >= k * m])
                         for t in range(m, len(v))])
    score = np.zeros(len(v))
    for i in range(m, len(residual)):
        past = residual[i - m:i]
        centre = np.median(past)
        score[m + i] = (residual[i] - centre) / max(1.4826 * np.median(np.abs(past - centre)), 1e-9)
    return score

score = seasonal_score(y, m)
worst = int(np.argmax(np.abs(score)))
print(f'most unusual day: {worst}, score {score[worst]:.1f}')
```

```text
most unusual day: 100, score 8.6
```

### Decomposition

The trend is a 7-day centred average; the season is the average, weekday by weekday, of what remains. Part 5 does better (STL).

```python
def split(v, m):
    half = m // 2
    trend = np.full(len(v), np.nan)
    for t in range(half, len(v) - half):
        trend[t] = v[t - half:t + half + 1].mean()
    phase = np.array([np.nanmean((v - trend)[p::m]) for p in range(m)])
    season = (phase - phase.mean())[np.arange(len(v)) % m]
    return trend, season, v - trend - season

trend, season, rest = split(y, m)
plt.figure(figsize=(9, 7))
plt.subplot(3, 1, 1); plt.plot(day, trend, color=BLUE, linewidth=2); plt.title('trend')
plt.subplot(3, 1, 2); plt.plot(day, season, color=GREEN, linewidth=1); plt.title('season')
plt.subplot(3, 1, 3); plt.plot(day, rest, 'o-', color=ORANGE, markersize=3); plt.title('remainder'); plt.xlabel('day')
plt.tight_layout()
plt.show()
```

![Figure 3](lesson.py_images/cell-010-1.png)

## Check

Trend, season and remainder must add back to the data, in any number type.

```python
gap = np.nanmax(np.abs(trend + season + rest - y))
print(f'largest gap: {gap:.1e}')
check(gap < 1e-9, 'the parts add back')
```

```text
largest gap: 2.8e-14
```

### Answer

Each question is a different use of "expected plus left over". The forecast repeats the last week; the scan finds day 100, the one that was made unusual; the autocorrelation peaks at lag 7, the weekly pattern; trend, season and remainder add back to the data.

## Limits

Each answer here is the simplest possible one. The seasonal score estimates its spread from a handful of past residuals, so it is nervous: ordinary days can score high. And the unusual day leaks into the moving average: the step in the trend around day 100 is not in the data, it is one value of 60 extra units spread over seven days.

## Exercises

1. Which of the four computations on this page are causal?
2. Change the unusual day: is the forecast of next week affected?

### Solutions

1. The forecast and the seasonal score. The trend is a centred average, which reads three days ahead, and the autocorrelation was computed once on the whole series.
2. No: the seasonal naive forecast copies days 133 to 139, and the unusual day is 100. Had it fallen in the last week, it would have been copied into the forecast.

## Summary

- Expected part plus what is left: $y_t = \hat y_t + e_t$.
- Forecast, outliers, correlation and decomposition are four uses of that split.
- A live answer must be causal.
