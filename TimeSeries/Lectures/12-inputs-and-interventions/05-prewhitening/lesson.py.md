# 12.5 Who follows whom: prewhitening

**Question.** A boiler and a room temperature: after how long, and for how long, does the room react?

**You need:** 8.5, 7.7. **You get:** the delay and shape of the effect of an input.

## The idea

With an input $x$ the output is a filtered past of it plus noise (**transfer function**):

$$y_t = c + \sum_{k\ge0} v_k\, x_{t-k} + N_t \tag{1}$$

The weights $v_k$ are the **impulse response**: the effect, $k$ steps later, of one unit of input. The cross-correlation of $x$ and $y$ (8.5) does **not** show them: the input has its own memory, which smears the picture.

**Prewhitening** (Box and Jenkins): fit an AR to $x$, and apply **that same filter** to $x$ and to $y$. The filtered input $\alpha_t$ is white, and then

$$v_k = r_{\alpha\beta}(k)\,\frac{\sigma_\beta}{\sigma_\alpha} \tag{2}$$

The first $k$ with a weight clearly different from zero is the **delay** $b$; a geometric tail says the effect is carried on.

## The picture

**Simulated** data: $y_t = 5 + \dfrac{2}{1-0.7B}x_{t-3} + N_t$.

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

x, y = column('heating.csv', 1), column('heating.csv', 2)
plt.figure(figsize=(9, 6))
plt.subplot(2, 1, 1); plt.plot(np.arange(100), x[:100], color=ORANGE, linewidth=1.2); plt.title('boiler')
plt.subplot(2, 1, 2); plt.plot(np.arange(100), y[:100], color=BLUE, linewidth=1.2); plt.title('room'); plt.xlabel('t')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-004-1.png)

## Compute

Cross-correlation before and after prewhitening.

```python
def cross(a, b, lags):
    return np.array([np.corrcoef(a[:len(a) - k], b[k:])[0, 1] for k in range(lags + 1)])

def prewhiten(x, y, lags):
    c = x - x.mean()
    g0, g1 = np.sum(c * c), np.sum(c[1:] * c[:-1])
    phi = g1 / g0
    alpha = (x[1:] - x.mean()) - phi * (x[:-1] - x.mean())
    beta = (y[1:] - y.mean()) - phi * (y[:-1] - y.mean())
    return cross(alpha, beta, lags) * np.std(beta) / np.std(alpha)

raw = cross(x, y, 15)
v = prewhiten(x, y, 15)
plt.figure(figsize=(9, 6))
plt.subplot(2, 1, 1); plt.bar(np.arange(16), raw, color=GRAY, width=0.5); plt.title('cross-correlation of x and y')
plt.subplot(2, 1, 2); plt.bar(np.arange(16), v, color=BLUE, width=0.5); plt.title('impulse response after prewhitening'); plt.xlabel('lag k')
plt.tight_layout()
plt.show()
print('v: ' + ' '.join(f'{w:.2f}' for w in v[:9]))
```

![Figure 2](lesson.py_images/cell-006-1.png)

```text
v: -0.08 -0.01 0.03 2.00 1.45 1.06 0.72 0.42 0.20
```

## Check

The recipe says $v_k = 0$ up to 2, then $2 \cdot 0.7^{k-3}$.

```python
truth = np.array([0 if k < 3 else 2 * 0.7 ** (k - 3) for k in range(9)])
worst = np.max(np.abs(v[:9] - truth))
print(f'largest distance from the recipe: {worst:.2f}')
check(worst < 0.35, 'the shape of the recipe')
```

```text
largest distance from the recipe: 0.13
```

### Answer

The room starts to react after **3 samples** and then each effect is about 0.7 of the one before: weights 2.00, 1.45, 1.06, 0.72, against 2, 1.4, 0.98, 0.69 in the recipe. Before that the weights are near zero. The plain cross-correlation is broad and does not show where the effect starts.

## Limits

The method assumes that $x$ is not driven by $y$. A thermostat breaks this: the room controls the boiler, and the cross-correlation then mixes the two directions. Use data where the input was set from outside.

## Exercises

1. What is the long-run effect of one more unit of boiler power?
2. Why filter $y$ with the model of $x$, and not with its own?

### Solutions

1. $2 / (1 - 0.7) \approx 6.7$.
2. Only the same filter on both keeps the relation (1) between them.

## Summary

- Whiten the input, filter the output the same way.
- The cross-correlation then shows the impulse response.
