# Linear algebra, seen as geometry

A course on matrices as movements of space: multiplication, systems of equations, bases and change of basis, eigenvalues, the exponential form, complex numbers and quantum mechanics. 247 lessons in 26 parts, written as notebooks on the ScienceSharp suite.

**State: all 247 lessons** written and run in three languages, not yet reviewed. Each lesson has the same text and cells in three notebooks: C# (`lesson.cs.ipynb`, the version written first), MatSharp (`lesson.m.ipynb`, the MATLAB language) and PySharp (`lesson.py.ipynb`, Python). Nothing keeps them in step: when a lesson changes, change all three.

Most printed numbers and figures agree. Differences: PySharp draws NumPy's random values, so the lessons with random data show other points and numbers in Python; results that are zero up to rounding (about 1e-16) can differ, as can the size of rounding errors themselves in part 20.

Where is linear algebra used? Start from [part 26](Lectures/26-where-linear-algebra-is-used/README.md): electronics, sound, images, graphics, robotics and fifteen more fields.

| Written | Lessons |
|---|---|
| [Part 1. Arrows, lists and spaces](Lectures/01-arrows-lists-and-spaces/README.md) | 8 |
| [Part 2. Matrices as movements of the plane and of space](Lectures/02-matrices-as-movements/README.md) | 9 |
| [Part 3. Multiplication as composition](Lectures/03-multiplication-as-composition/README.md) | 9 |
| [Part 4. A system of equations, two pictures](Lectures/04-two-pictures/README.md) | 9 |
| [Part 5. Elimination and factorisation](Lectures/05-elimination-and-factorisation/README.md) | 9 |
| [Part 6. Vector spaces, independence, dimension](Lectures/06-vector-spaces/README.md) | 8 |
| [Part 7. The four fundamental subspaces](Lectures/07-four-subspaces/README.md) | 8 |
| [Part 8. Bases and change of basis](Lectures/08-bases-and-change-of-basis/README.md) | 11 |
| [Part 9. Orthogonality and projections](Lectures/09-orthogonality-and-projections/README.md) | 9 |
| [Part 10. Orthonormal bases and least squares](Lectures/10-orthonormal-bases-and-least-squares/README.md) | 9 |
| [Part 11. Determinants as area and volume](Lectures/11-determinants/README.md) | 8 |
| [Part 12. Complex numbers](Lectures/12-complex-numbers/README.md) | 9 |
| [Part 13. Eigenvalues and eigenvectors](Lectures/13-eigenvalues-and-eigenvectors/README.md) | 10 |
| [Part 14. Diagonalisation, powers, Jordan form](Lectures/14-diagonalisation-powers-jordan-form/README.md) | 9 |
| [Part 15. The exponential form](Lectures/15-the-exponential-form/README.md) | 11 |
| [Part 16. Symmetric and positive definite matrices](Lectures/16-symmetric-and-positive-definite/README.md) | 9 |
| [Part 17. The singular value decomposition](Lectures/17-the-singular-value-decomposition/README.md) | 10 |
| [Part 18. Complex vector spaces](Lectures/18-complex-vector-spaces/README.md) | 9 |
| [Part 19. Fourier as a change of basis](Lectures/19-fourier-as-a-change-of-basis/README.md) | 8 |
| [Part 20. Numbers in a computer](Lectures/20-numbers-in-a-computer/README.md) | 9 |
| [Part 21. Graphs, chains and networks](Lectures/21-graphs-chains-and-networks/README.md) | 8 |
| [Part 22. Data, images and learning](Lectures/22-data-images-and-learning/README.md) | 8 |
| [Part 23. States and measurements](Lectures/23-states-and-measurements/README.md) | 10 |
| [Part 24. Evolution in time](Lectures/24-evolution-in-time/README.md) | 10 |
| [Part 25. Several systems, entanglement, circuits](Lectures/25-several-systems/README.md) | 10 |
| [Part 26. Where linear algebra is used](Lectures/26-where-linear-algebra-is-used/README.md) | 20 |

[PLAN.md](PLAN.md) lists the parts, every lesson, what the suite needed and the order of work.

## Installation

The .NET 11 SDK, `jupytersharp` and three kernels:

| Notebook | Kernel | Version |
|---|---|---|
| `lesson.cs.ipynb` | `NDSharp.JupyterSharp.Kernel` | 0.1.0-net11-preview.9 or later |
| `lesson.m.ipynb` | `MatSharp.JupyterSharp.Kernel` | 0.1.0-net11-preview.17 or later, with `MatSharp.NDSharp` 0.1.1-net11-preview.13 |
| `lesson.py.ipynb` | `PySharp.JupyterSharp.Kernel` | 0.1.1-net11-preview.15 or later |

As of 2026-12-29 these versions are not on the public package feed. To run from source:

```powershell
$k = 'D:\Dev\BuildArtifacts\Courses\kernels'
dotnet publish ..\..\NDSharp\src\NDSharp.JupyterSharp.Kernel -c Release -o $k\ndsharp
dotnet publish ..\..\MatSharp\src\MatSharp.JupyterSharp.Kernel -c Release -o $k\matsharp
dotnet publish ..\..\PySharp\src\PySharp.JupyterSharp.Kernel -c Release -p:PySharpExternalNatives=true -o $k\pysharp
$env:JUPYTERSHARP_KERNEL_PATHS = "$k\ndsharp;$k\matsharp;$k\pysharp"
cd Lectures\02-matrices-as-movements\01-read-the-columns
jupytersharp run lesson.cs.ipynb --in-place --markdown lesson.cs.md
jupytersharp run lesson.m.ipynb --in-place --markdown lesson.m.md
jupytersharp run lesson.py.ipynb --in-place --markdown lesson.py.md
```

The `lesson.*.md` files and `lesson.*_images` folders are generated: edit only the notebooks.
