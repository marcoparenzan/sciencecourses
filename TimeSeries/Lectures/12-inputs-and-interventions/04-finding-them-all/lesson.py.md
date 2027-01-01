# 12.4 Finding them all

**Question.** Nobody says when. Can a program find the four disturbances and name them?

**You need:** 12.3, 9.1. **You get:** an iterative search that names what it finds.

## The idea

The iterative procedure (Chang, Tiao and Chen, 1988):

1. fit an ARMA to the series and take the residuals;
2. at **every** time and for **every** kind, estimate $\omega$ and its $\tau$;
3. if the largest $|\tau|$ passes a critical value, record it and **remove** its effect from the series;
4. repeat from 2 until nothing passes.

$\sigma$ is estimated from the **median** absolute residual, which outliers do not inflate. With $n=400$ and four kinds there are 1600 tries at every round: the critical value must be high, 3.5 to 4.5, not 2.

The weak point is step 1. A level shift makes the series look far more persistent than it is.

## The picture

The **simulated** series: four disturbances at samples 60, 140, 220 and 310.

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

def nelder_mead(f, start, step=0.2, iterations=400):
    """The minimum of f by the simplex method, enough for a few parameters."""
    n = len(start)
    simplex = [np.array(start, dtype=float)] + [np.array(start, dtype=float) + step * np.eye(n)[i] for i in range(n)]
    values = [f(p) for p in simplex]
    for it in range(iterations):
        order = sorted(range(n + 1), key=lambda i: values[i])
        simplex, values = [simplex[i] for i in order], [values[i] for i in order]
        if values[-1] - values[0] < 1e-10:
            break
        centre = sum(simplex[:-1]) / n
        mirror = centre + (centre - simplex[-1])
        fm = f(mirror)
        if fm < values[0]:
            far = centre + 2 * (centre - simplex[-1])
            ff = f(far)
            simplex[-1], values[-1] = (far, ff) if ff < fm else (mirror, fm)
        elif fm < values[-2]:
            simplex[-1], values[-1] = mirror, fm
        else:
            near = centre + 0.5 * (simplex[-1] - centre)
            fn = f(near)
            if fn < values[-1]:
                simplex[-1], values[-1] = near, fn
            else:
                simplex = [simplex[0]] + [simplex[0] + 0.5 * (p - simplex[0]) for p in simplex[1:]]
                values = [values[0]] + [f(p) for p in simplex[1:]]
    return simplex[int(np.argmin(values))]

def decay(n, at, delta):
    x = np.zeros(n)
    x[at:] = delta ** np.arange(n - at)
    return x

def ar1_fit(y):
    c = y - y.mean()
    return np.sum(c[1:] * c[:-1]) / np.sum(c * c)

y = column('disturbed.csv', 1)
plt.figure(figsize=(9, 3.8)); plt.plot(np.arange(len(y)), y, color=GRAY, linewidth=1); plt.xlabel('t')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

The search twice: with $\phi$ estimated on the whole series, and with $\phi$ estimated on the first 140 samples, before the level changes.

```python
kinds = ('Additive', 'Innovational', 'LevelShift', 'Temporary')

def shape(kind, n, at, phi):
    if kind == 'Additive':
        return np.eye(n)[at]
    if kind == 'LevelShift':
        return (np.arange(n) >= at).astype(float)
    return decay(n, at, phi if kind == 'Innovational' else 0.9)

def find(y, mean, phi, critical=4.5):
    n = len(y)
    adjusted, found = y.copy(), []
    signatures = {}
    for kind in kinds:
        s = shape(kind, n, 0, phi)
        signatures[kind] = s - np.concatenate([[0], phi * s[:-1]])
    while len(found) < 10:
        c = adjusted - mean
        e = c - np.concatenate([[0], phi * c[:-1]])
        sigma = 1.4826022185056018 * np.median(np.abs(e))
        best = None
        for kind in kinds:
            s = signatures[kind]
            squares = np.cumsum(s * s)
            # cross[at] = sum of s[k] e[at + k] over what is left of the sample.
            cross = np.convolve(e, s[::-1])[n - 1:]
            square = squares[::-1]
            tau = cross / (sigma * np.sqrt(square))
            at = int(np.argmax(np.abs(tau)))
            if best is None or abs(tau[at]) > abs(best[3]):
                best = (at, kind, cross[at] / square[at], tau[at])
        if abs(best[3]) < critical:
            break
        found.append(best)
        adjusted = adjusted - best[2] * shape(best[1], n, best[0], phi)
    return found, adjusted

mean = np.median(y[:100])
for name, upto in (('whole series', len(y)), ('first 140', 140)):
    c = y[:upto] - y[:upto].mean()
    phi = np.sum(c[1:] * c[:-1]) / np.sum(c * c)
    print(f'phi from {name}: {phi:.2f}')
    for at, kind, size, tau in sorted(find(y, mean, phi)[0]):
        print(f'   {at:4} {kind:12} size {size:5.1f}  t {tau:5.1f}')
```

```text
phi from whole series: 0.94
     60 Additive     size   8.3  t   9.1
    140 Temporary    size   6.8  t   5.9
    220 Innovational size   5.5  t   4.8
    310 LevelShift   size   9.6  t   8.9
phi from first 140: 0.64
     60 Additive     size   8.1  t   8.9
    140 Innovational size   6.0  t   5.6
    220 LevelShift   size   7.2  t  17.5
    310 Temporary    size   9.2  t   9.9
```

## Check

The series with the effects removed: its autocorrelation at lag 1 must come back to the recipe (0.7).

```python
c = y[:140] - y[:140].mean()
cleaned = find(y, mean, np.sum(c[1:] * c[:-1]) / np.sum(c * c))[1]
before, after = ar1_fit(y), ar1_fit(cleaned)
plt.figure(figsize=(9, 3.8)); plt.plot(np.arange(len(y)), y, color=GRAY, linewidth=1); plt.plot(np.arange(len(y)), cleaned, color=BLUE, linewidth=1); plt.xlabel('t')
plt.show()
print(f'lag 1 autocorrelation: {before:.2f} as recorded, {after:.2f} after removing the effects')
check(abs(after - 0.7) < 0.1, 'close to the recipe')
```

![Figure 2](lesson.py_images/cell-008-1.png)

```text
lag 1 autocorrelation: 0.94 as recorded, 0.69 after removing the effects
```

### Answer

It finds all four, at 60, 140, 220 and 310, but the names depend on the model. With $\phi$ estimated on the whole series (0.94) only the additive one at 60 is named correctly: the others are confused, because the disturbances themselves inflated $\phi$. With $\phi = 0.64$ from the first 140 samples all four are right, and removing their effects brings the lag-1 autocorrelation from 0.94 back to 0.69.

## Limits

The search is greedy: one disturbance at a time, each judged with the others still in place, and two close ones can hide each other. It uses the whole series, so it is for **studying the past**, not for an alarm (9). Knowing a quiet stretch was a help that real data may not give.

## Exercises

1. Why is the standard deviation of the residuals a bad scale here?
2. What does a critical value of 2 produce on 400 clean samples?

### Solutions

1. The disturbances are inside it: they raise the scale and hide themselves.
2. Dozens of false outliers: with 1600 tries, 5 % of them pass 2.

## Summary

- Search every time and kind, remove, repeat.
- The model used to search decides the names.
