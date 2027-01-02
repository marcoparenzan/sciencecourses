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

```matlab
% Helpers of this lesson
function check(condition, what)
  if ~condition, error('check failed: %s', what); end
end

% A number with at most this many decimals.
function s = num(x, digits)
  if nargin < 2, digits = 4; end
  s = sprintf('%.*f', digits, x + 0);
  if any(s == '.'), s = regexprep(s, '\.?0+$', ''); end
  if strcmp(s, '-0'), s = '0'; end
end

function s = show(v, digits)
  s = '[';
  for k = 1:numel(v)
    if k > 1, s = [s ' ']; end
    if nargin < 2          % four decimals, or at most this many
      t = sprintf('%.4f', v(k) + 0);
      if strcmp(t, '-0.0000'), t = '0.0000'; end
    else
      t = num(v(k), digits);
    end
    s = [s t];
  end
  s = [s ']'];
end

function arrow3(v, color, label)
  if nargin < 3, label = ''; end
  quiver3(0, 0, 0, v(1), v(2), v(3), 0, 'Color', color, 'LineWidth', 2, 'DisplayName', label);
  hold on
end

% 3-D axes: a box of half side radius, seen from this direction.
function space(radius, elevation, azimuth)
  hold on
  view(azimuth + 90, elevation);
  xlim(radius * 4 / 3 * [-1 1]); ylim(radius * 4 / 3 * [-1 1]); zlim(radius * [-1 1]);
  grid on
end

% A matrix, one row per line, with the columns aligned.
function s = showm(A, digits)
  if nargin < 2, digits = 4; end
  if size(A, 2) == 0, s = '[no columns]'; return, end
  width = zeros(1, size(A, 2));
  for i = 1:size(A, 1)
    for j = 1:size(A, 2), width(j) = max(width(j), length(num(A(i, j), digits))); end
  end
  s = '';
  for i = 1:size(A, 1)
    if i > 1, s = [s sprintf('\n')]; end
    s = [s '['];
    for j = 1:size(A, 2)
      t = num(A(i, j), digits);
      s = [s ' ' repmat(' ', 1, width(j) - length(t) + (j > 1)) t];
    end
    s = [s ' ]'];
  end
end

% A basis of the null space: one column for each free variable, which is 1 while the other free ones are 0.
function N = special_solutions(A)
  [R, pivots] = rref(A);
  free = [];
  for c = 1:size(A, 2)
    if ~any(pivots == c), free = [free c]; end
  end
  N = zeros(size(A, 2), numel(free));
  for k = 1:numel(free)
    N(free(k), k) = 1;
    for i = 1:numel(pivots), N(pivots(i), k) = -R(i, free(k)); end
  end
end
```

```matlab
list = {eye(2), zeros(2), [2 1; 1 2], [1 0; 0 0], [0 1; 1 0], [0 -1; 1 0], [1 1; 0 2], [1 1; 0 1]};
names = {'I', '0', '[2 1; 1 2]', '[1 0; 0 0]', '[0 1; 1 0]', '[0 -1; 1 0]', '[1 1; 0 2]', '[1 1; 0 1]'};
props = {'inv', 'diag', 'normal', 'sym', 'orth', 'posdef', 'proj'};
has = zeros(8, 7);
for i = 1:8
  A = list{i};
  disc = (A(1,1) - A(2,2))^2 + 4 * A(1,2) * A(2,1);
  has(i, 1) = abs(det(A)) > 1e-12;
  has(i, 2) = disc ~= 0 || (A(1,2) == 0 && A(2,1) == 0);
  has(i, 3) = isequal(A' * A, A * A');
  has(i, 4) = isequal(A, A');
  has(i, 5) = isequal(A' * A, eye(2));
  has(i, 6) = has(i, 4) && A(1,1) > 0 && det(A) > 0;
  has(i, 7) = has(i, 4) && isequal(A * A, A);
end
fprintf('%-12s %s\n', '', sprintf('%-7s', props{:}))
for i = 1:8
  row = '';
  for j = 1:7
    if has(i, j), row = [row 'yes    ']; else, row = [row '-      ']; end
  end
  fprintf('%-12s %s\n', names{i}, row)
end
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

```matlab
figure('Position', [100 100 800 600])
hold on
for i = 1:8
  for j = 1:7
    if has(i, j), plot(j, 9 - i, 's', 'Color', '#2a78d6', 'MarkerSize', 16); end
  end
  text(-1.3, 9 - i, names{i})
end
for j = 1:7, text(j - 0.3, 8.8, props{j}); end
xlim([-1.5 7.7]); ylim([0.3 9.3])
```

![Figure 1](lesson.m_images/cell-005-1.png)

## Check

The arrows of the map, tested on the eight matrices: symmetric ⇒ normal ⇒ diagonalisable, orthogonal ⇒ normal and invertible, positive definite ⇒ symmetric and invertible. Then the trap: the quarter turn is normal, and no **real** $Q$ diagonalises it.

```matlab
for i = 1:8
  v = has(i, :);
  check(~v(4) || v(3), 'symmetric is normal')
  check(~v(3) || v(2), 'normal is diagonalisable')
  check(~v(5) || (v(3) && v(1)), 'orthogonal is normal and invertible')
  check(~v(6) || (v(4) && v(1)), 'positive definite is symmetric and invertible')
  check(~v(7) || v(4), 'an orthogonal projection is symmetric')
end
T = [0 -1; 1 0];
d = (T(1,1) - T(2,2))^2 + 4 * T(1,2) * T(2,1);
fprintf('quarter turn: discriminant %d, eigenvalues +i and -i\n', d)
check(d < 0, 'no real eigenvalues')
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
