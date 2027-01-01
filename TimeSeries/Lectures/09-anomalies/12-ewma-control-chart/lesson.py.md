# 9.12 EWMA: a chart for small drifts

**Question.** A filling machine drifts by less than one standard deviation. Which chart notices first?

**You need:** 9.5, 4.2. **You get:** a chart between the single value and the cumulative sum.

## The idea

A **Shewhart chart** looks at one value and alarms beyond $\pm3\sigma$: good for jumps, almost blind to small shifts. **CUSUM** (9.5) accumulates deviations. In between, the **exponentially weighted moving average** (Roberts, 1959), the smoothing of 4.2 used as an alarm:

$$z_t = \lambda y_t + (1-\lambda) z_{t-1}, \qquad z_0 = \mu_0 \tag{1}$$

With the machine in order,

$$\operatorname{sd}(z_t) = \sigma\sqrt{\frac{\lambda}{2-\lambda}\left(1-(1-\lambda)^{2t}\right)} \tag{2}$$

and the alarm is raised when $|z_t-\mu_0|$ passes $L$ of these. Small $\lambda$: long memory, small shifts. $\lambda = 1$ is the Shewhart chart. A chart is judged by its **average run length**: samples until an alarm, long when nothing happened, short when something did.

## The picture

**Simulated** pack weights, target 500 g, standard deviation 2 g. From pack 150 the mean is 1.2 g higher.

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

def ols(X, y):
    beta = np.linalg.lstsq(X, y, rcond=None)[0]
    e = y - X @ beta
    errors = np.sqrt(e @ e / (len(y) - X.shape[1]) * np.diag(np.linalg.inv(X.T @ X)))
    return beta, errors, e

def adf(y):
    """The augmented Dickey-Fuller statistic with a constant and floor((n - 1)^(1/3)) lagged differences."""
    k = int(np.floor((len(y) - 1) ** (1 / 3) + 1e-9))
    d = np.diff(y)
    X = np.array([[1.0, y[t]] + [d[t - i] for i in range(1, k + 1)] for t in range(k, len(d))])
    beta, errors, e = ols(X, d[k:])
    return beta[1] / errors[1]

y = column('filling.csv', 1)
t = np.arange(len(y))
plt.figure(figsize=(9, 3.6)); plt.plot(t, y, color=GRAY, linewidth=1); plt.plot([150, 150], [494, 506], color=ORANGE, linewidth=1.5); plt.xlabel('pack')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

Three charts on the same data, each in its own units, with its alarm limit. Target and $\sigma$ are the ones declared for the machine.

```python
def ewma(y, target, sigma, lam):
    z, out = target, []
    for i, v in enumerate(y):
        z = lam * v + (1 - lam) * z
        out.append((z - target) / (sigma * np.sqrt(lam / (2 - lam) * (1 - (1 - lam) ** (2 * (i + 1))))))
    return np.array(out)

def cusum(y, target, sigma, slack=0.5):
    up, down, out = 0.0, 0.0, []
    for v in y:
        w = (v - target) / sigma
        up, down = max(0.0, up + w - slack), max(0.0, down - w - slack)
        out.append(up if up >= down else -down)
    return np.array(out)

charts = (('Shewhart', ewma(y, 500, 2, 1.0), 3.0), ('EWMA 0.2', ewma(y, 500, 2, 0.2), 2.86), ('CUSUM', cusum(y, 500, 2), 4.77))
for name, score, limit in charts:
    before = int(np.sum(np.abs(score[:150]) > limit))
    hits = [i for i in range(150, 300) if abs(score[i]) > limit]
    print(f'{name}: samples in alarm before the change {before}, first alarm after it ' + (f'pack {hits[0]}' if hits else 'never'))
plt.figure(figsize=(9, 7.5))
for panel, (name, score, limit) in enumerate(charts):
    plt.subplot(3, 1, panel + 1); plt.plot(t, score, color=BLUE, linewidth=1)
    plt.plot(t, np.full(len(t), limit), '--', color=GRAY); plt.plot(t, np.full(len(t), -limit), '--', color=GRAY); plt.title(name)
plt.tight_layout()
plt.show()
```

![Figure 2](lesson.py_images/cell-006-1.png)

```text
Shewhart: samples in alarm before the change 0, first alarm after it pack 185
EWMA 0.2: samples in alarm before the change 1, first alarm after it pack 167
CUSUM: samples in alarm before the change 0, first alarm after it pack 167
```

## Check

One series proves little. The average run length over many simulated ones, with no shift and with a shift of $0.6\sigma$.

```python
def run_length(chart, limit, shift, seed):
    rng = np.random.default_rng(seed)
    total = 0
    for trial in range(100):
        hits = np.nonzero(np.abs(chart(shift + rng.normal(size=1500))) > limit)[0]
        total += hits[0] + 1 if len(hits) else 1500
    return total / 100

shifted = []
for name, chart, limit in (('Shewhart', lambda e: ewma(e, 0, 1, 1.0), 3.0), ('EWMA 0.2', lambda e: ewma(e, 0, 1, 0.2), 2.86), ('CUSUM', lambda e: cusum(e, 0, 1), 4.77)):
    quiet, late = run_length(chart, limit, 0.0, 1), run_length(chart, limit, 0.6, 2)
    shifted.append(late)
    print(f'{name:9} run length: {quiet:4.0f} with no shift, {late:3.0f} with a shift of 0.6 sigma')
check(shifted[1] < shifted[0] / 2 and shifted[2] < shifted[0] / 2, 'memory finds small shifts sooner')
```

```text
Shewhart  run length:  331 with no shift, 121 with a shift of 0.6 sigma
EWMA 0.2  run length:  392 with no shift,  21 with a shift of 0.6 sigma
CUSUM     run length:  371 with no shift,  24 with a shift of 0.6 sigma
```

### Answer

On this series EWMA and CUSUM both alarm at pack 167, 17 packs after the change, and the Shewhart chart at 185. One run is luck in part: over hundreds of simulated series with a shift of $0.6\sigma$, the average wait is about 24 packs with EWMA or CUSUM and about 116 with Shewhart, while all three give a false alarm only about once in 370 packs. The Python cell simulates fewer series, so its averages differ a little.

## Limits

The limits assume independent normal values around a known target. With memory in the data the charts alarm far too often: chart the residuals of a model (9.1). Estimating target and spread from a short sample adds its own error.

## Exercises

1. Which chart for a sensor that jumps by $5\sigma$?
2. Why are the EWMA limits narrower at the first samples?

### Solutions

1. The Shewhart chart.
2. $z$ starts at the target and has not yet had time to spread: equation (2).

## Summary

- EWMA remembers with fading weights.
- Compare charts by their run lengths, not by one series.
