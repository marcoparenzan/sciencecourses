# 18.10 The map of matrices

**Question.** Invertible, symmetric, orthogonal, normal, positive definite, projection, diagonalisable: which of these contains which?

**You need:** 10.2, 14.1, 16.5, 18.5. **You get:** one map of the square matrices and their factorisations.

## The picture

Among square matrices the families nest like this:

```text
square
├─ invertible                          (cuts across everything below)
└─ diagonalisable                      A = X Λ X⁻¹
   └─ normal   AᵀA = AAᵀ               A = U Λ U*   (U unitary, maybe complex)
      ├─ symmetric   A = Aᵀ            A = Q Λ Qᵀ   (Q real orthogonal)
      │  ├─ positive definite          all λ > 0
      │  ├─ projection  A² = A         λ is 0 or 1
      │  └─ real diagonal
      └─ orthogonal  AᵀA = I           all |λ| = 1
         └─ permutation
```

Two families are not branches of one another but **overlap**: a swap of two axes is symmetric and orthogonal. Only $I$ is at once positive definite and a projection.

And every matrix, square or not, has $A = CR$ (7.9) and $A = U\Sigma V^\mathsf{T}$ (17.2), with the pseudoinverse $V\Sigma^+U^\mathsf{T}$ (17.7). Square ones also have $PA = LU$ (5.7), $A = QR$ (10.4) and, over the complex numbers, the Jordan form (14.6).

## Equations

Eight $2\times2$ matrices, one for each region of the map, and seven properties. For a $2\times2$ matrix, diagonalisable over the complex numbers means

$$(a-d)^2 + 4bc \ne 0 \quad\text{(two different eigenvalues)}, \quad\text{or}\quad b = c = 0 \text{ and } a = d \tag{1}$$

and a symmetric matrix is positive definite when $a>0$ and $\det A>0$ (16.5).

## Compute

```ndsharp
double[][,] matrices = [Matrix([1, 0], [0, 1]), Matrix([0, 0], [0, 0]), Matrix([2, 1], [1, 2]), Matrix([1, 0], [0, 0]),
    Matrix([0, 1], [1, 0]), Matrix([0, -1], [1, 0]), Matrix([1, 1], [0, 2]), Matrix([1, 1], [0, 1])];
string[] names = ["I", "0", "[2 1; 1 2]", "[1 0; 0 0]", "[0 1; 1 0]", "[0 -1; 1 0]", "[1 1; 0 2]", "[1 1; 0 1]"];
string[] props = ["inv", "diag", "normal", "sym", "orth", "posdef", "proj"];

static double[,] Times(double[,] a, double[,] b) =>
    Matrix([a[0, 0] * b[0, 0] + a[0, 1] * b[1, 0], a[0, 0] * b[0, 1] + a[0, 1] * b[1, 1]],
           [a[1, 0] * b[0, 0] + a[1, 1] * b[1, 0], a[1, 0] * b[0, 1] + a[1, 1] * b[1, 1]]);
static bool Same(double[,] a, double[,] b) => a.Cast<double>().SequenceEqual(b.Cast<double>());

static bool[] Family(double[,] A)
{
    double det = A[0, 0] * A[1, 1] - A[0, 1] * A[1, 0];
    double disc = Math.Pow(A[0, 0] - A[1, 1], 2) + 4 * A[0, 1] * A[1, 0];
    var T = Transpose(A);
    bool symmetric = Same(A, T);
    return [Math.Abs(det) > 1e-12,
            disc != 0 || (A[0, 1] == 0 && A[1, 0] == 0),
            Same(Times(T, A), Times(A, T)),
            symmetric,
            Same(Times(T, A), Matrix([1, 0], [0, 1])),
            symmetric && A[0, 0] > 0 && det > 0,
            symmetric && Same(Times(A, A), A)];
}

bool[][] has = matrices.Select(Family).ToArray();
Console.WriteLine($"{"",-12} " + string.Concat(props.Select(p => $"{p,-7}")));
for (int i = 0; i < 8; i++)
    Console.WriteLine($"{names[i],-12} " + string.Concat(has[i].Select(v => $"{(v ? "yes" : "-"),-7}")));
```

```text
             inv    diag   normal sym    orth   posdef proj   
I            yes    yes    yes    yes    yes    yes    yes    
0            -      yes    yes    yes    -      -      yes    
[2 1; 1 2]   yes    yes    yes    yes    -      yes    -      
[1 0; 0 0]   -      yes    yes    yes    -      -      yes    
[0 1; 1 0]   yes    yes    yes    yes    yes    -      -      
[0 -1; 1 0]  yes    yes    yes    -      yes    -      -      
[1 1; 0 2]   yes    yes    -      -      -      -      -      
[1 1; 0 1]   yes    -      -      -      -      -      -      
```

The same table as a picture: a square where the matrix has the property. Rows are the matrices, columns the properties, in the order of the table.

```ndsharp
NewFigure(8, 6);
for (int i = 0; i < 8; i++)
{
    for (int j = 0; j < 7; j++)
        if (has[i][j]) Plot([j + 1], [8 - i], Blue, 1, "s", null, 16);
    Text(-1.3, 8 - i, names[i]);
}
for (int j = 0; j < 7; j++) Text(j + 0.7, 8.8, props[j]);
XLim(-1.5, 7.7); YLim(0.3, 9.3);
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Check

The arrows of the map, tested on the eight matrices: symmetric ⇒ normal ⇒ diagonalisable, orthogonal ⇒ normal and invertible, positive definite ⇒ symmetric and invertible. Then the trap: the quarter turn is normal, and no **real** $Q$ diagonalises it.

```ndsharp
foreach (var v in has)
{
    Check(!v[3] || v[2], "symmetric is normal");
    Check(!v[2] || v[1], "normal is diagonalisable");
    Check(!v[4] || (v[2] && v[0]), "orthogonal is normal and invertible");
    Check(!v[5] || (v[3] && v[0]), "positive definite is symmetric and invertible");
    Check(!v[6] || v[3], "an orthogonal projection is symmetric");
}
var turn = matrices[5];
double d = Math.Pow(turn[0, 0] - turn[1, 1], 2) + 4 * turn[0, 1] * turn[1, 0];
Console.WriteLine($"quarter turn: discriminant {d}, eigenvalues +i and -i");
Check(d < 0, "no real eigenvalues");
```

```text
quarter turn: discriminant -4, eigenvalues +i and -i
```

### Answer

They nest: symmetric and orthogonal matrices are both normal, and normal matrices are diagonalisable by a **unitary** matrix. Invertibility is independent of that chain: the Jordan block is invertible and not diagonalisable, the zero matrix is diagonal and not invertible. A real orthogonal matrix is enough only for the **symmetric** ones: the quarter turn is normal, but its eigenvalues are $\pm i$, so it needs complex eigenvectors (13.5, 18.5).

## Limits

Eight examples cannot prove an inclusion, they can only disprove one; the proofs are in the lessons named. "Projection" means here the orthogonal projection (9.5): an oblique one satisfies $A^2=A$ without being symmetric. With rounded numbers every equality test needs a tolerance (20.2).

## Exercises

1. Give a matrix with $A^2=A$ that is not symmetric.
2. Which matrices are both orthogonal and positive definite?

### Solutions

1. $\begin{bmatrix}1&1\\0&0\end{bmatrix}$, an oblique projection.
2. Only $I$: all $|\lambda| = 1$ and all $\lambda > 0$.

## Summary

- Normal contains symmetric and orthogonal; diagonalisable contains normal.
- Real orthogonal diagonalisation is exactly for symmetric matrices.
