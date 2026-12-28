# Linear algebra, seen as geometry: course plan

From an arrow in the plane to entangled qubits. Every matrix is first a picture of what it does to space, then a table of numbers.
**247 lessons in 26 parts**, numbered part.chapter: 8.3 is the third chapter of part 8. Every chapter is one lesson: one notebook that can be published as a single lecture.

Status (2026-12-28): **222 lessons written and run in C#** (parts 1-19 and 23-26); parts 20-22, 25 lessons, are not written. None has been reviewed.

The order of the core topics (elimination, the four subspaces, projections, determinants, eigenvalues, singular values) takes its inspiration from Gilbert Strang's teaching of linear algebra. Text, figures, examples and exercises are written for this course.

## The ideas that run through the course

| Idea | What the reader sees | Where |
|---|---|---|
| A matrix is a movement of space | Its columns are where the basis arrows land | 2, then everywhere |
| A product is one movement after another | The order matters, and it shows | 3 |
| A system has two pictures | Rows: lines and planes that meet. Columns: arrows that must add up to **b** | 4, 5, 7, 10 |
| A vector is not its coordinates | The same arrow, different numbers in different bases | 8, 13, 14, 17, 19, 23 |
| Some directions do not turn | Eigenvectors are the axes on which a matrix is simple | 13, 14, 16 |
| The exponential turns rates into movements | From e^x to e^(iθ), e^(At) and e^(−iHt/ħ) | 12, 15, 24 |
| Every matrix is rotate, stretch, rotate | The singular value decomposition | 17 |

## How a lesson is built

The same sections as in the electronics course, with one change: the picture comes before the algebra.

1. **Question.** One concrete question, answerable at the end.
2. **You need / You get.**
3. **The picture.** A figure that shows the answer before any formula, and the table of symbols.
4. **Equations.** Numbered; they lead, the code follows.
5. **Compute.** Cells that draw and calculate.
6. **Check.** A second, independent way to the same result, with the answer to the question.
7. **Limits.** Where the idea or the numerics stop working.
8. **Exercises**, with solutions.
9. **Summary.**

Fixed conventions:

- The imaginary unit is **i** (the electronics course writes j).
- Column vectors. A basis is a matrix B whose columns are the basis vectors: v = B·[v]_B.
- One colour for each role in every figure: first basis arrow and its image blue, second orange, third green; data grey; result black.
- Figures of transformations show the grid before and after, with equal axis scales.
- Each lesson names the pictures it relies on by lesson number, so a part can be read on its own.

## Parts

### A. The geometry of matrices

| Part | Title | Lessons |
|---|---|---|
| 1 | Arrows, lists and spaces | 8 |
| 2 | Matrices as movements of the plane and of space | 9 |
| 3 | Multiplication as composition | 9 |

### B. Systems and subspaces

| Part | Title | Lessons |
|---|---|---|
| 4 | A system of equations, two pictures | 9 |
| 5 | Elimination and factorisation | 9 |
| 6 | Vector spaces, independence, dimension | 8 |
| 7 | The four fundamental subspaces | 8 |
| 8 | Bases and change of basis | 11 |

### C. Length, angle and volume

| Part | Title | Lessons |
|---|---|---|
| 9 | Orthogonality and projections | 9 |
| 10 | Orthonormal bases and least squares | 9 |
| 11 | Determinants as area and volume | 8 |

### D. Complex numbers, eigenvalues, exponentials

| Part | Title | Lessons |
|---|---|---|
| 12 | Complex numbers | 9 |
| 13 | Eigenvalues and eigenvectors | 10 |
| 14 | Diagonalisation, powers, Jordan form | 9 |
| 15 | The exponential form | 11 |

### E. The great decompositions

| Part | Title | Lessons |
|---|---|---|
| 16 | Symmetric and positive definite matrices | 9 |
| 17 | The singular value decomposition | 10 |
| 18 | Complex vector spaces | 9 |
| 19 | Fourier as a change of basis | 8 |

### F. Linear algebra at work

| Part | Title | Lessons |
|---|---|---|
| 20 | Numbers in a computer | 9 |
| 21 | Graphs, chains and networks | 8 |
| 22 | Data, images and learning | 8 |

### G. Quantum mechanics

| Part | Title | Lessons |
|---|---|---|
| 23 | States and measurements | 10 |
| 24 | Evolution in time | 10 |
| 25 | Several systems, entanglement, circuits | 10 |

### H. Where linear algebra is used

| Part | Title | Lessons |
|---|---|---|
| 26 | Where linear algebra is used, one page for each field | 20 |

## Lessons

### 1. Arrows, lists and spaces

1.1 A vector three ways: arrow, list, point
1.2 Adding arrows and scaling them
1.3 Linear combinations: what two arrows can reach
1.4 Length and distance
1.5 The dot product: angle and shadow
1.6 Lines and planes through the origin, and away from it
1.7 Three dimensions, then n
1.8 The cross product and oriented area

### 2. Matrices as movements of the plane and of space

2.1 Read the columns: where the basis arrows land
2.2 What "linear" means: grids stay grids, the origin stays put
2.3 Stretching and reflecting
2.4 Rotations
2.5 Shears
2.6 Projections that flatten
2.7 Maps between different dimensions
2.8 Movements of 3D space
2.9 Translations and homogeneous coordinates

### 3. Multiplication as composition

3.1 One movement after another
3.2 Rows by columns, derived from composition
3.3 Four readings of the same product
3.4 Why AB is not BA
3.5 Associativity, powers, and the identity
3.6 The inverse: undoing a movement
3.7 When there is no way back
3.8 The transpose and what it reverses
3.9 Block multiplication

### 4. A system of equations, two pictures

4.1 The row picture: where lines meet
4.2 The column picture: how much of each arrow
4.3 Three unknowns: planes in space
4.4 One solution, none, or infinitely many
4.5 A singular system seen both ways
4.6 The matrix form Ax = b
4.7 Solving is running a movement backwards
4.8 Nearly parallel lines: small errors, large changes
4.9 Workshop: currents, mixtures and balances

### 5. Elimination and factorisation

5.1 Elimination does not move the solution
5.2 Each step is a matrix
5.3 Pivots and back substitution
5.4 Exchanging rows: permutations
5.5 Gauss-Jordan and the inverse
5.6 A = LU
5.7 PA = LU and many right-hand sides
5.8 The cost of elimination
5.9 Banded and sparse matrices

### 6. Vector spaces, independence, dimension

6.1 Vector spaces: what the rules allow
6.2 Subspaces
6.3 Span
6.4 Linear independence
6.5 Basis
6.6 Dimension
6.7 Spaces whose vectors are polynomials and functions
6.8 Spaces whose vectors are matrices

### 7. The four fundamental subspaces

7.1 The column space: what can be reached
7.2 The null space: what is sent to zero
7.3 Reduced row echelon form
7.4 All solutions: one particular plus the null space
7.5 Rank
7.6 Row space and left null space
7.7 The big picture: two spaces on each side, at right angles
7.8 Rank one: the building block

### 8. Bases and change of basis

8.1 The same arrow, other numbers
8.2 The change of basis matrix, and which way it goes
8.3 Back and forth: B and its inverse
8.4 Oblique grids in the plane
8.5 A linear map in another basis: B⁻¹AB
8.6 Choosing the basis that makes a map simple
8.7 Similar matrices: one movement, many tables
8.8 Different bases for input and output
8.9 Active and passive: moving the arrow or moving the axes
8.10 Frames in 3D: camera, robot, aircraft
8.11 Change of basis for polynomials

### 9. Orthogonality and projections

9.1 Right angles between vectors and between subspaces
9.2 Orthogonal complements
9.3 Projection onto a line
9.4 Projection onto a plane and onto a subspace
9.5 Projection matrices: P² = P
9.6 Reflections
9.7 The closest point is found at right angles
9.8 Inner products other than the dot product
9.9 Cauchy-Schwarz and the triangle inequality

### 10. Orthonormal bases and least squares

10.1 Why orthonormal coordinates are free
10.2 Orthogonal matrices: rigid movements
10.3 Gram-Schmidt
10.4 A = QR
10.5 Householder reflections and Givens rotations
10.6 When there is no solution: least squares
10.7 Fitting a line, seen in both pictures
10.8 Fitting curves and planes
10.9 Orthogonal polynomials

### 11. Determinants as area and volume

11.1 Area of a parallelogram
11.2 Sign and orientation
11.3 Three rules that fix the determinant
11.4 Computing by elimination
11.5 Cofactors and the permutation formula
11.6 det(AB) = det A · det B
11.7 Cramer's rule and the adjugate
11.8 Change of variables: the Jacobian

### 12. Complex numbers

12.1 A number that turns by a quarter
12.2 The complex plane
12.3 Product: lengths multiply, angles add
12.4 Conjugate and division
12.5 A complex number is a 2×2 matrix
12.6 Powers and roots
12.7 Polynomials and their roots
12.8 Maps of the complex plane
12.9 Elimination with complex numbers

### 13. Eigenvalues and eigenvectors

13.1 Directions that do not turn
13.2 The characteristic polynomial
13.3 Trace and determinant
13.4 Reading eigenvalues from the picture: stretch, shear, projection, reflection
13.5 Rotations have no real eigenvectors
13.6 Complex pairs: a rotation in disguise
13.7 Repeated eigenvalues
13.8 The power method
13.9 Gershgorin's discs
13.10 Eigenvectors of maps on functions

### 14. Diagonalisation, powers, Jordan form

14.1 A = SΛS⁻¹: change to the eigenvector basis
14.2 Powers of a matrix
14.3 Fibonacci and other recurrences
14.4 Stability of repeated steps
14.5 When diagonalisation fails
14.6 Jordan form
14.7 Schur's triangular form
14.8 Cayley-Hamilton
14.9 Maps that commute share eigenvectors

### 15. The exponential form

15.1 e^x: the quantity that grows at its own rate
15.2 The series of the exponential
15.3 e^(iθ) = cos θ + i sin θ, as motion on a circle
15.4 The polar form r·e^(iθ)
15.5 The exponential of a matrix
15.6 x' = Ax: the solution is e^(At)x₀
15.7 Phase portraits: nodes, saddles, spirals, centres
15.8 Oscillators and coupled oscillators
15.9 Generators of rotations: antisymmetric matrices
15.10 Rotations in 3D: axis, angle, Rodrigues' formula
15.11 e^(A+B) is not e^A·e^B

### 16. Symmetric and positive definite matrices

16.1 Real eigenvalues, perpendicular eigenvectors
16.2 The spectral theorem
16.3 Quadratic forms
16.4 Ellipses and principal axes
16.5 Positive definite: five tests
16.6 Cholesky factorisation
16.7 Minima, maxima, saddles
16.8 The Rayleigh quotient
16.9 Small vibrations and normal modes

### 17. The singular value decomposition

17.1 A circle becomes an ellipse
17.2 Singular values and singular vectors
17.3 A = UΣVᵀ: rotate, stretch, rotate
17.4 The four subspaces again, with orthonormal bases
17.5 Best approximation of low rank
17.6 Compressing an image
17.7 The pseudoinverse
17.8 Norms and the condition number
17.9 Polar decomposition
17.10 SVD against eigenvalues

### 18. Complex vector spaces

18.1 The inner product needs a conjugate
18.2 The adjoint
18.3 Hermitian matrices
18.4 Unitary matrices
18.5 Normal matrices and the spectral theorem
18.6 Projectors and the resolution of the identity
18.7 Bras, kets and outer products
18.8 Functions of a matrix
18.9 The Pauli matrices

### 19. Fourier as a change of basis

19.1 Sines and cosines as orthogonal directions
19.2 Fourier series as coordinates
19.3 The roots of unity as a basis
19.4 The discrete Fourier transform matrix
19.5 The fast Fourier transform as a factorisation
19.6 Circulant matrices and convolution
19.7 Filtering is multiplying in the eigenbasis
19.8 Cosine transform and image compression

### 20. Numbers in a computer

20.1 Floating point: what is stored
20.2 Conditioning and stability
20.3 Why pivoting matters
20.4 Why the normal equations lose digits
20.5 Iterative solvers: Jacobi and Gauss-Seidel
20.6 Conjugate gradients
20.7 The QR algorithm for eigenvalues
20.8 Krylov subspaces
20.9 Randomised methods

### 21. Graphs, chains and networks

21.1 Incidence matrices
21.2 Kirchhoff's laws are the four subspaces
21.3 The graph Laplacian
21.4 Cutting a graph with an eigenvector
21.5 Markov chains
21.6 PageRank
21.7 Non-negative matrices: Perron-Frobenius
21.8 Linear programming: corners of a polytope

### 22. Data, images and learning

22.1 A data set is a matrix
22.2 Covariance
22.3 Principal components
22.4 Regularised least squares
22.5 Classification by projection
22.6 Kalman's filter as repeated projection
22.7 Gradient descent on a quadratic
22.8 A neural network layer: a linear map and a bend

### 23. States and measurements

23.1 Two experiments that ordinary probability does not explain
23.2 A state is a unit vector
23.3 Amplitudes and the Born rule
23.4 Measuring in another basis
23.5 The qubit and the Bloch sphere
23.6 Observables are Hermitian matrices
23.7 Expectation and variance
23.8 Commutators and uncertainty
23.9 Spin and the Stern-Gerlach experiment
23.10 Density matrices: what we do not know

### 24. Evolution in time

24.1 Evolution preserves length: unitary matrices
24.2 The Schrödinger equation for two levels
24.3 U(t) = e^(−iHt/ħ)
24.4 Energy eigenstates and phases
24.5 Precession on the Bloch sphere
24.6 Rabi oscillations
24.7 SU(2) and rotations of space
24.8 From a chain of sites to the particle in a box
24.9 The harmonic oscillator and ladder operators
24.10 Perturbation theory

### 25. Several systems, entanglement, circuits

25.1 The tensor product
25.2 Operators on composite systems
25.3 Product states and entangled states
25.4 The Schmidt decomposition is an SVD
25.5 Partial trace and reduced states
25.6 Bell's inequality
25.7 Quantum gates as matrices
25.8 Teleportation
25.9 Deutsch-Jozsa and Grover
25.10 The quantum Fourier transform

### 26. Where linear algebra is used

One page for each field: the problems it solves with matrices, and one worked example. It is a selection, not a complete list.

26.1 Electronics
26.2 Sound and music
26.3 Images
26.4 Computer graphics and games
26.5 Robotics
26.6 Mechanics and structures
26.7 Control systems
26.8 Telecommunications
26.9 Error-correcting codes and ciphers
26.10 Chemistry
26.11 Economics
26.12 Finance
26.13 Data and machine learning
26.14 Ranking pages and networks
26.15 Probability and random processes
26.16 Biology and populations
26.17 Positioning and surveying
26.18 Tomography and medical imaging
26.19 Heat, diffusion and fields
26.20 Quantum computing

## Languages and tools

**C#** comes first: `lesson.cs.ipynb` is the reference notebook, on the short functions of `NDSharp.Science`. **MatSharp** (`lesson.m.ipynb`) and **PySharp** (`lesson.py.ipynb`) twins with the same text and cells follow later. All run in JupyterSharp.

There is no course library: what is missing is added to the base libraries of the suite.

## What the suite needs

### C#

Added on 2026-12-28 to `NDSharp.Plot` and `NDSharp.Science`: arrows, polygons and moved grids in the plane; arrows, lines, points and planes in space; `Rref`, `NullSpace`, `Orth` and matrix printing; then complex matrices, `Eig`, `EigSymmetric`, `EigHermitian`, `Svd`, `Cholesky`, `MatrixFunction` (which covers the square root and logarithm of symmetric matrices), the complex `Expm`, `DftMatrix`, complex arrows, circles and `Surface`; then `Kron`, `PartialTrace`, `Bloch` and `BlochSphere`. Still missing: animation (optional).

### MatSharp and PySharp, for the twins

Probed on 2026-12-28 by running one cell per feature on the installed MatSharp kernel and on the PySharp kernel built on 2026-12-23 in `BuildArtifacts`. C# (`NDSharp.Science`) was **not** probed.

| Feature | MatSharp | PySharp | First needed |
|---|---|---|---|
| Arrows in the plane | `quiver` runs | `quiver` missing | 1.1 |
| Filled polygons | `fill` runs | not probed | 2.1 |
| 3D lines | `plot3` missing | runs | 1.6 |
| 3D arrows | `quiver3` missing | `quiver` missing | 1.7 |
| Surfaces and planes | `surf` missing | `plot_surface` missing | 4.3 |
| `rref`, `null`, `orth` | missing | (not in NumPy) | 7.3 |
| `sqrtm`, `logm` | missing | not probed | 17.9, 18.8 |
| `jordan` | missing | (not in NumPy) | 14.6, by hand |
| Animation | not probed | `matplotlib.animation` missing | optional |

`expm`, `eig` (also with complex results), `svd` and `kron` run in MatSharp. A cell that runs has not been checked for correct values or for a correct figure.

3D drawing is the main gap: half of the geometry of parts 1, 2, 4, 7, 9 and 10 needs it. NDSharp.Plot already has a 3D camera, lines and scatter.

## Order of work

| Step | Content | State |
|---|---|---|
| 0 | C# drawing and subspace functions in the suite | done |
| 1 | Pilot: 2.1, 4.1, 4.2 and 8.1 in C#, read in VS Code | done; 2.1 opened in VS Code |
| 2 | Parts 1-4 and 8: the geometric heart of the course | written and run |
| 3 | Parts 5-7, 9-11: completes the core of a first course | written and run |
| 4 | Parts 12-19: complex numbers, eigenvalues, exponentials, decompositions | written and run |
| 5 | Parts 23-25: quantum mechanics | written and run |
| 6 | Parts 20-22: applications and numerics | next |
| 7 | MatSharp and PySharp twins, after the missing functions above | |
| 8 | Part 26: the fields of application | written and run |

The web site (reading, labs, **Run all**) is decided after step 2. Candidate labs: drag the basis arrows and watch the grid; find the eigen-directions by hand; rotate the Bloch sphere.

## Decisions (2026-12-28)

1. The lessons do not mention the inspiration of this plan.
2. C# first; MatSharp and PySharp later.
3. The name is `LinearAlgebra`.
