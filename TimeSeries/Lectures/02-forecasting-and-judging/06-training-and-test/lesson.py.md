# 2.6 Training and test

**Question.** A more flexible model always fits the past better. Why not use the most flexible one?

**You need:** 2.4. **You get:** why the fit on the past says little about the future.

## The idea

A model has parameters chosen to make the errors small **on the data it sees**, the training set. That error is not the one that matters: we care about data not yet seen, the **test set**, which in time series is always the *later* part.

Adding parameters can only lower the training error. Beyond some point the extra freedom follows the noise, which will not repeat: the test error rises. This is **overfitting**.

A polynomial trend of degree $k$ is the clearest case:

$$\hat y_t = \beta_0 + \beta_1 s + \dots + \beta_k s^k, \qquad s = t/n \tag{1}$$

fitted by least squares. Outside the training range the high powers take over, and extrapolation goes wherever the last wiggle points.

## The picture

**Simulated** data: a gently bending rise with noise. Fit on the first 45 points, test on the last 15.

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

def fit(v, degree, train):
    s = np.arange(len(v)) / len(v)
    x = np.array([s ** k for k in range(degree + 1)]).T
    beta = np.linalg.lstsq(x[:train], v[:train], rcond=None)[0]
    return x @ beta

y, t = column('curve.csv', 1), np.arange(60)
plt.figure(figsize=(9, 4.5)); plt.plot(t, y, 'o', color=GRAY, markersize=4, label='data')
for degree, color in ((1, GREEN), (2, BLUE), (7, ORANGE)):
    plt.plot(t, fit(y, degree, 45), color=color, linewidth=2, label=f'degree {degree}')
plt.ylim(0, 70); plt.xlabel('t'); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

```python
for degree in (0, 1, 2, 3, 5, 7):
    f = fit(y, degree, 45)
    print(f'degree {degree}: training RMSE {rmse(y[:45], f[:45]):.2f}   test RMSE {rmse(y[45:], f[45:]):.2f}')
```

```text
degree 0: training RMSE 8.80   test RMSE 14.35
degree 1: training RMSE 3.28   test RMSE 5.94
degree 2: training RMSE 3.05   test RMSE 2.95
degree 3: training RMSE 2.99   test RMSE 9.41
degree 5: training RMSE 2.95   test RMSE 39.18
degree 7: training RMSE 2.79   test RMSE 146.67
```

## Check

The training error can never rise when the degree does.

```python
training = [rmse(y[:45], fit(y, k, 45)[:45]) for k in range(8)]
check(all(training[k] <= training[k - 1] + 1e-9 for k in range(1, 8)), 'training error never rises')
print('checked')
```

```text
checked
```

### Answer

Because the training error only measures how well the past is reproduced. It falls from 8.80 at degree 0 to 2.79 at degree 7, while the test error is best at degree 2 (2.95) and reaches 146.67 at degree 7. In `float` the degree 7 fit cannot even be computed: at 7 digits its columns look dependent. `Decimal128` computes it, and it is just as bad: precision does not cure overfitting.

## Limits

One split is one experiment (2.7), and choosing the degree by looking at the test error spends the test set (2.8). High powers are also numerically delicate: narrow types lose digits in them first.

## Exercises

1. Why are time series never split at random into training and test?
2. With 10 times more data, would degree 7 still overfit as much?

### Solutions

1. A random split would put future points in the training set, which reality never does.
2. Less: with more points per parameter there is less room to follow the noise. Extrapolating a high power stays risky.

## Summary

- The training error rewards freedom; only unseen data judge.
- In time the test set comes after the training set.
