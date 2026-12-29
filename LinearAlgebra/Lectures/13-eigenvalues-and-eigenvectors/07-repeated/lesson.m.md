# 13.7 Repeated eigenvalues

**Question.** $2I$ and $\begin{bmatrix}2&1\\0&2\end{bmatrix}$ have the same eigenvalues. Do they have the same eigenvectors?

**You need:** 13.2, 6.6. **You get:** algebraic and geometric multiplicity.

## The picture

```matlab
% Helpers of this lesson
function check(condition, what)
  if ~condition, error('check failed: %s', what); end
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

function circle(radius, centre, color, width)
  if nargin < 1, radius = 1; end
  if nargin < 2, centre = [0 0]; end
  if nargin < 3, color = '#8c8c8c'; end
  if nargin < 4, width = 1; end
  t = linspace(0, 2 * pi, 241);
  plot(centre(1) + radius * cos(t), centre(2) + radius * sin(t), 'Color', color, 'LineWidth', width); hold on
end
```

```matlab
A = [2 0; 0 2]; B = [2 1; 0 2];
figure('Position', [100 100 1000 500])
matrices = {A, B}; names = {'all directions kept', 'one direction kept'};
angles = linspace(0, 2 * pi, 17);
for k = 1:2
  subplot(1, 2, k)
  for t = angles(1:16)
    v = [cos(t); sin(t)];
    w = matrices{k} * v;
    plot([v(1) w(1)], [v(2) w(2)], 'Color', '#2a78d6', 'LineWidth', 1), hold on
  end
  circle(), axis equal, xlim([-3 3]), ylim([-3 3]), title(names{k})
end
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

The **algebraic** multiplicity of $\lambda$ is how often it is a root; the **geometric** multiplicity is $\dim N(A - \lambda I)$:

$$1 \le \text{geometric} \le \text{algebraic} \tag{1}$$

When they differ, there are not enough eigenvectors: the matrix is **defective**.

## Compute

```matlab
for k = 1:2
  N = special_solutions(matrices{k} - 2 * eye(2));
  fprintf('geometric multiplicity %d\n', size(N, 2))
end
```

```text
geometric multiplicity 2
geometric multiplicity 1
```

## Check

```matlab
check(isequal(poly(A), poly(B)), 'same polynomial')
check(size(special_solutions(A - 2 * eye(2)), 2) == 2 && size(special_solutions(B - 2 * eye(2)), 2) == 1, '2 and 1')
disp('same eigenvalues, different eigenvectors')
```

```text
same eigenvalues, different eigenvectors
```

### Answer

No. $2I$ keeps every direction; the other keeps only the $x$ axis.

## Limits

In floating point a repeated root splits into two close ones: deciding "repeated" needs a tolerance.

## Exercises

1. Is every matrix with distinct eigenvalues non-defective?
2. Geometric multiplicity of 0 for the zero matrix of size 3?

### Solutions

1. Yes.
2. 3.

## Summary

- Repeated roots may or may not bring enough eigenvectors.
