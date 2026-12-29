# 26.10 Chemistry

**Question.** How many molecules of each kind balance the burning of propane?

**You need:** 7.2, 7.3.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Balance a reaction | atoms × substances | null space (7.3) |
| Independent reactions in a mixture | stoichiometric matrix | rank (6.4) |
| Reaction rates | rate matrix | exponential (15.6) |
| Molecular orbitals | Hamiltonian matrix | eigenvalues (13.2) |
| Molecular vibrations | stiffness and mass | normal modes (16.9) |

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
def showm(A, digits=4):
    """A matrix, one row per line, with the columns aligned."""
    A = np.asarray(A)
    if A.shape[1] == 0:
        return '[no columns]'
    text = [[num(x, digits) for x in row] for row in A]
    width = [max(len(row[j]) for row in text) for j in range(A.shape[1])]
    return '\n'.join('[ ' + '  '.join(t.rjust(w) for t, w in zip(row, width)) + ' ]' for row in text)
def special_solutions(A):
    """A basis of the null space: one column for each free variable, which is 1 while the other free ones are 0."""
    R = np.array(A, dtype=float)
    rows, cols = R.shape
    pivots, r = [], 0
    for c in range(cols):
        if r == rows:
            break
        best = r + int(np.argmax(np.abs(R[r:, c])))
        if abs(R[best, c]) < 1e-12:
            continue
        R[[r, best]] = R[[best, r]]
        R[r] = R[r] / R[r, c]
        for i in range(rows):
            if i != r:
                R[i] = R[i] - R[i, c] * R[r]
        pivots.append(c)
        r += 1
    free = [c for c in range(cols) if c not in pivots]
    basis = np.zeros((cols, len(free)))
    for k, f in enumerate(free):
        basis[f, k] = 1
        for i, p in enumerate(pivots):
            basis[p, k] = -R[i, f]
    return basis
```

```python
A = np.array([[3, 0, -1, 0], [8, 0, 0, -2], [0, 2, -2, -1]])   # rows C, H, O; columns C3H8, O2, CO2, H2O
basis = special_solutions(A)
n = basis[:, 0] / basis[0, 0]
plt.figure(figsize=(7, 4))
plt.bar([1, 2, 3, 4], n, color=BLUE)
plt.text(0.8, 1.2, 'C3H8'); plt.text(1.8, 5.2, 'O2'); plt.text(2.8, 3.2, 'CO2'); plt.text(3.8, 4.2, 'H2O')
plt.ylim(0, 6); plt.title('molecules in the balanced reaction')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$n_1\,\mathrm{C_3H_8} + n_2\,\mathrm{O_2} \to n_3\,\mathrm{CO_2} + n_4\,\mathrm{H_2O}$: atoms are conserved, one equation for each element.

$$An = 0 \tag{1}$$

## Compute

```python
print('A =\n' + showm(A))
print(f'n = {show(n, 2)}')
```

```text
A =
[ 3  0  -1   0 ]
[ 8  0   0  -2 ]
[ 0  2  -2  -1 ]
n = [1 5 3 4]
```

## Check

```python
check(np.abs(A @ n).max() < 1e-9, 'atoms conserved')
check(np.abs(n - np.array([1, 5, 3, 4])).max() < 1e-9, '1, 5, 3, 4')
print('C3H8 + 5 O2 -> 3 CO2 + 4 H2O')
```

```text
C3H8 + 5 O2 -> 3 CO2 + 4 H2O
```

### Answer

$\mathrm{C_3H_8} + 5\,\mathrm{O_2} \to 3\,\mathrm{CO_2} + 4\,\mathrm{H_2O}$.

## Limits

A null space of dimension 2 or more means that two independent reactions are mixed, and balancing alone does not fix the proportions.
