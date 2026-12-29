# 26.11 Economics

**Question.** Two industries use each other's products. How much must each produce to leave 50 and 30 units for consumers?

**You need:** 5.5, 14.4.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Input-output of an economy | consumption matrix | solve with I − A (5.5) |
| Prices that clear markets | exchange matrix | eigenvector (13.1) |
| Best mix under constraints | constraint matrix | linear programming |
| Trends and forecasts | design matrix | least squares (10.6) |

## The picture

```python
# Helpers of this lesson
import numpy as np
import matplotlib.pyplot as plt
BLUE, ORANGE, GREEN, GRAY, BLACK = '#2a78d6', '#eb6834', '#1b9e5a', '#8c8c8c', '#000000'
def check(condition, what):
    if not condition:
        raise AssertionError('check failed: ' + what)
def num(x, digits=4):
    """A number with at most this many decimals."""
    text = f'{float(x) + 0.0:.{digits}f}'
    if '.' in text:
        text = text.rstrip('0').rstrip('.')
    return '0' if text == '-0' else text
def show(v, digits=None):
    """A vector on one line: four decimals, or at most this many."""
    values = np.asarray(v).flatten()
    if digits is None:
        return '[' + ' '.join(f'{float(x) + 0.0:.4f}' for x in values) + ']'
    return '[' + ' '.join(num(x, digits) for x in values) + ']'
```

```python
A = np.array([[0.2, 0.3], [0.4, 0.1]])
demand = np.array([50.0, 30.0])
rounds = [demand]
for k in range(8):
    rounds.append(demand + A @ rounds[-1])
rounds = np.array(rounds)
step = np.arange(len(rounds))
plt.figure(figsize=(7, 4.5))
plt.plot(step, rounds[:, 0], 'o-', color=BLUE, label='industry 1')
plt.plot(step, rounds[:, 1], 'o-', color=ORANGE, label='industry 2')
plt.xlabel('rounds of orders'); plt.legend(loc='lower right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

Producing $x$ consumes $Ax$. What is left must meet the demand:

$$(I - A)x = d, \qquad x = d + Ad + A^2d + \cdots \tag{1}$$

The series converges because $\rho(A) < 1$.

## Compute

```python
x = np.linalg.solve(np.eye(2) - A, demand)
print(f'production {show(x, 3)}')
```

```text
production [90 73.333]
```

## Check

```python
check(abs(x[0] - 90) < 1e-9 and abs(x[1] - 220.0 / 3) < 1e-9, '90 and 73.33')
check(np.abs(np.linalg.eigvals(A)).max() < 1, 'productive economy')
print('demand met')
```

```text
demand met
```

### Answer

90 and 73.33 units.

## Limits

Fixed proportions, no capacity limits and no prices: a first model.
