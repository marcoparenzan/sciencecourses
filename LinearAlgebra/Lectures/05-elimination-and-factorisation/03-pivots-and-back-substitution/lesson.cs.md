# 5.3 Pivots and back substitution

**Question.** Solve $x + 2y + z = 2$, $3x + 8y + z = 12$, $4y + z = 2$ by hand, in a way a computer can follow.

**You need:** 5.2. **You get:** the algorithm that solves linear systems.

## The picture

```ndsharp
double[,] A = Matrix([1, 2, 1], [3, 8, 1], [0, 4, 1]);
double[] b = [2, 12, 2];

NewFigure(12, 5);
Subplot(1, 2, 1); Space(4, 25, -55); Planes([[1, 2, 1, 2], [3, 8, 1, 12], [0, 4, 1, 2]]); Point3([2, 1, -2], Black, 60); Title("the system");
Subplot(1, 2, 2); Space(4, 25, -55); Planes([[1, 2, 1, 2], [0, 2, -2, 6], [0, 0, 5, -10]]); Point3([2, 1, -2], Black, 60); Title("after elimination");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

The planes changed, the point did not.

## Equations

Work column by column. The entry we divide by is the **pivot**:

$$\left[\begin{array}{ccc|c}\mathbf{1}&2&1&2\\3&8&1&12\\0&4&1&2\end{array}\right] \to \left[\begin{array}{ccc|c}1&2&1&2\\0&\mathbf{2}&-2&6\\0&0&\mathbf{5}&-10\end{array}\right] \tag{1}$$

Then **back substitution**, from the last row up: $z = -2$, then $y$, then $x$.

## Compute

```ndsharp
double[] Eliminate(double[,] a, double[] rhs)
{
    int n = rhs.Length;
    var u = (double[,])a.Clone(); var c = (double[])rhs.Clone();
    for (int k = 0; k < n; k++)
    {
        Console.WriteLine($"pivot {k + 1}: {u[k, k]:0.####}");
        for (int i = k + 1; i < n; i++)
        {
            double m = u[i, k] / u[k, k];
            for (int j = k; j < n; j++) u[i, j] -= m * u[k, j];
            c[i] -= m * c[k];
        }
    }
    var x = new double[n];
    for (int i = n - 1; i >= 0; i--)
    {
        double s = c[i];
        for (int j = i + 1; j < n; j++) s -= u[i, j] * x[j];
        x[i] = s / u[i, i];
    }
    return x;
}
var solution = Eliminate(A, b);
Console.WriteLine("solution: " + Show(solution, "0.####"));
```

```text
pivot 1: 1
pivot 2: 2
pivot 3: 5
solution: [2 1 -2]
```

## Check

```ndsharp
Console.WriteLine("A x = " + Show(Multiply(A, solution), "0.####"));
Check(Norm(solution.Map(new double[] { 2, 1, -2 }, (p, q) => p - q)) < 1e-12, "(2, 1, -2)");
```

```text
A x = [2 12 2]
```

### Answer

$x = 2$, $y = 1$, $z = -2$. The pivots are 1, 2 and 5.

## Limits

The algorithm above divides by `u[k, k]`: it fails when a pivot is zero (5.4) and loses accuracy when one is tiny (20.3).

## Exercises

1. What is the product of the pivots?
2. Which row operations appear for a triangular $A$?

### Solutions

1. 10, the determinant (11.4).
2. None below the diagonal: go straight to back substitution.

## Summary

- Forward: make the matrix triangular, one pivot per column.
- Backward: solve from the last unknown.
