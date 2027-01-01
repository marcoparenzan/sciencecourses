# 2.4 MAE and RMSE

**Question.** Two forecasts have the same average error. Can one still be clearly worse?

**You need:** 1.7. **You get:** the two everyday error measures and how they differ.

## The idea

With errors $e_t = y_t - \hat y_t$:

$$\mathrm{MAE} = \frac1n\sum|e_t| \qquad \mathrm{RMSE} = \sqrt{\frac1n\sum e_t^2} \tag{1}$$

Both are in the units of the data. RMSE squares before averaging, so one error of 10 weighs like a hundred errors of 1. In fact

$$\mathrm{RMSE}^2 = \mathrm{MAE}^2 + \mathrm{Var}(|e|) \tag{2}$$

so $\mathrm{RMSE} \ge \mathrm{MAE}$, with equality only when all errors have the same size. The gap measures how **uneven** they are.

Choose by the consequences. If twice the error costs twice as much, use MAE; if large misses are disproportionately harmful, use RMSE. From 1.7: the first rewards the median, the second the mean.

The sign is lost in both. Report also the **bias**, the average of $e_t$.

## The picture

Two **invented** sets of 20 errors with the same MAE.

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

steady = np.array([2.0 if i % 2 == 0 else -2.0 for i in range(20)])
spiky = np.array([21.0 if i == 13 else (1.0 if i % 2 == 0 else -1.0) for i in range(20)])
plt.figure(figsize=(9, 4.2))
plt.plot(np.arange(20), steady, 'o', color=BLUE, label='steady'); plt.plot(np.arange(20), spiky, 'o', color=ORANGE, label='one large miss')
plt.xlabel('forecast number'); plt.ylabel('error'); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
for name, e in (('steady', steady), ('spiky', spiky)):
    print(f'{name:<8} MAE {np.mean(np.abs(e)):.3f}  RMSE {np.sqrt(np.mean(e ** 2)):.3f}  bias {e.mean():.3f}')
```

```text
steady   MAE 2.000  RMSE 2.000  bias 0.000
spiky    MAE 2.000  RMSE 4.796  bias 1.100
```

## Check

Equation (2) on real forecast errors: seasonal naive on the **simulated** energy series.

```python
y = column('energy.csv', 1)
e = y[7:] - y[:-7]
m, r = np.mean(np.abs(e)), np.sqrt(np.mean(e ** 2))
print(f'MAE {m:.2f}, RMSE {r:.2f}, bias {e.mean():.2f}')
check(abs(r * r - m * m - np.var(np.abs(e))) < 1e-8, 'equation (2)')
```

```text
MAE 17.01, RMSE 21.15, bias 0.63
```

### Answer

Yes. Both invented sets have MAE 2, but RMSE 2.0 against 4.8: the second hides one miss of 21. Which is worse depends on what that miss costs.

## Limits

Both depend on the units: an error of 5 kWh cannot be compared with an error of 5 degrees, or a large building with a small one. Lesson 2.5.

## Exercises

1. For normal errors, what is RMSE divided by MAE?
2. Can a forecast with a large bias have a small MAE?

### Solutions

1. For normal errors with mean zero, $\sqrt{\pi/2}\approx1.25$. Here it is 21.15/17.01 = 1.24.
2. No: the MAE is at least the absolute value of the bias.

## Summary

- MAE weighs errors in proportion, RMSE punishes the large ones.
- Their gap shows how uneven the errors are.
- Report the bias too.
