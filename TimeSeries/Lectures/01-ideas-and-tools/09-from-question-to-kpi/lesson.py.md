# 1.9 From a question to a KPI: why we analyse a series

**Question.** We have the data and the methods. Where do we start?

**You need:** 1.2. **You get:** the order in which to think about a problem.

## The idea

Not from either. Start from **why**, then **what**, then **how** (the "golden circle" of S. Sinek), a habit used in [SignalLab](https://github.com/marcoparenzan/SignalLab):

| | Question | Example |
|---|---|---|
| **Why** | Which decision, which indicator? | Keep the line producing: lower downtime. |
| **What** | Which analysis answers it? | Detect faults early; forecast the load. |
| **How** | Which method and tool? | CUSUM, hysteresis, in C# or Python. |

An indicator (KPI) is a number with a definition, a unit, a period and a target, computed from data. If no decision changes with its value, it is not one.

$$\text{availability} = \frac{\text{planned time} - \text{downtime}}{\text{planned time}} \tag{1}$$

A method chosen before the question tends to answer a different one.

## The picture

One hour of a **simulated** production line: running or stopped.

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

running, t = column('line.csv', 4), np.arange(3600)
plt.figure(figsize=(9, 4.2)); plt.plot(t, running, color=BLUE, linewidth=1.5); plt.ylim(-0.1, 1.2); plt.xlabel('second'); plt.title('1 = running')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

The indicator, with its definition in the code.

```python
up = running.sum()
value = up / len(running)
print(f'planned {len(running)} s, downtime {len(running) - up:.0f} s, availability {100 * value:.2f} %, target 95 %: {"met" if value >= 0.95 else "missed"}')
```

```text
planned 3600 s, downtime 300 s, availability 91.67 %, target 95 %: missed
```

## Check

The same number, counted as stops.

```python
stops = sum(1 for i in range(1, 3600) if running[i] == 0 and running[i - 1] == 1)
down = int(np.sum(running == 0))
print(f'{stops} stops, {down / stops:.0f} s each on average')
check(abs(1 - down / 3600 - running.mean()) < 1e-12, 'same indicator')
```

```text
2 stops, 150 s each on average
```

### Answer

With why: the decision and its indicator. For the line the availability is 91.67 % against a target of 95 %: two stops of 150 seconds on average. Only then is it worth asking which analysis would shorten them.

## Limits

Indicators can be met by gaming them: a planned stop that is not counted improves availability without improving anything. One number never tells the whole story (9.10).

## Exercises

1. Write why, what and how for the energy bill of a building.
2. What is missing from "reduce anomalies by 10 %"?

### Solutions

1. Why: pay less; what: forecast the daily consumption and find the waste; how: a model with temperature and calendar, and a seasonal score.
2. A definition of anomaly, a period, a starting value, and what it is for.

## Summary

- Why, what, how: in this order.
- A KPI has definition, unit, period, target.
