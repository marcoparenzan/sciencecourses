# 11.5 Cofactors and the permutation formula

**Question.** Is there a formula for the determinant without any division?

**You need:** 11.3. **You get:** the expansion by cofactors and the sum over permutations.

## The picture

The six terms of a 3×3 determinant pick one entry from each row and column:

```ndsharp
int[][] perms = [[0, 1, 2], [1, 2, 0], [2, 0, 1], [0, 2, 1], [2, 1, 0], [1, 0, 2]];
NewFigure(12, 6);
for (int k = 0; k < 6; k++)
{
    Subplot(2, 3, k + 1);
    var cells = Enumerable.Range(0, 3).Select(i => Enumerable.Range(0, 3).Select(j => perms[k][i] == j ? (k < 3 ? 1.0 : -1.0) : 0).ToArray()).ToArray();
    Image(cells, 0, 3, 0, 3, topFirst: true, min: -2, max: 2);
    Title(k < 3 ? "+" : "-");
}
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$\det A = \sum_{\sigma} \operatorname{sign}(\sigma)\, a_{1\sigma(1)}a_{2\sigma(2)}\cdots a_{n\sigma(n)} \tag{1}$$

$n!$ terms. Grouping them by the first row gives the **cofactor expansion**:

$$\det A = \sum_j (-1)^{1+j} a_{1j}\det M_{1j} \tag{2}$$

where $M_{1j}$ is $A$ without row 1 and column $j$.

## Compute

```ndsharp
double Cofactor(double[,] m)
{
    int n = m.GetLength(0);
    if (n == 1) return m[0, 0];
    double total = 0;
    for (int j = 0; j < n; j++)
    {
        var minor = new double[n - 1, n - 1];
        for (int r = 1; r < n; r++) for (int c = 0, t = 0; c < n; c++) if (c != j) minor[r - 1, t++] = m[r, c];
        total += (j % 2 == 0 ? 1 : -1) * m[0, j] * Cofactor(minor);
    }
    return total;
}
double[,] A = Matrix([1, 2, 1], [3, 8, 1], [0, 4, 1]);
double sum = 0;
for (int k = 0; k < 6; k++) sum += (k < 3 ? 1 : -1) * A[0, perms[k][0]] * A[1, perms[k][1]] * A[2, perms[k][2]];
Console.WriteLine($"six terms: {sum}, cofactors: {Cofactor(A)}");
for (int n = 5; n <= 20; n += 5) Console.WriteLine($"n = {n,2}: {Enumerable.Range(1, n).Aggregate(1.0, (p, v) => p * v):0.##E+0} terms");
```

```text
six terms: 10, cofactors: 10
n =  5: 1.2E+2 terms
n = 10: 3.63E+6 terms
n = 15: 1.31E+12 terms
n = 20: 2.43E+18 terms
```

## Check

```ndsharp
Check(sum == 10 && Cofactor(A) == 10, "10");
Console.WriteLine("agrees with elimination");
```

```text
agrees with elimination
```

### Answer

Yes, (1), but with $n!$ terms it is useless for computing beyond small sizes.

## Limits

$20! \approx 2.4\cdot10^{18}$: years of computing, against a few thousand operations by elimination.

## Exercises

1. Which row should one expand along?
2. Does (1) show that integer matrices have integer determinants?

### Solutions

1. Any; choose one with many zeros (with the right signs).
2. Yes.

## Summary

- Permutations define it; elimination computes it.
