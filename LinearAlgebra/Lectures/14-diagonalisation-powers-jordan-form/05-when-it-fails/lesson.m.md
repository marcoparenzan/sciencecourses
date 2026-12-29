# 14.5 When diagonalisation fails

**Question.** Why can $\begin{bmatrix}3&1\\0&3\end{bmatrix}$ not be diagonalised?

**You need:** 13.7, 14.1. **You get:** the obstruction, and what is near it.

## The picture

Make the eigenvalues slightly different, $3$ and $3+\varepsilon$: the two eigenvectors close up.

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

% An arrow in the plane from start to start + v.
function arrow(v, color, label, start, width)
  if nargin < 3, label = ''; end
  if nargin < 4, start = [0 0]; end
  if nargin < 5, width = 2; end
  quiver(start(1), start(2), v(1), v(2), 0, 'Color', color, 'LineWidth', width, 'DisplayName', label);
  hold on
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
figure('Position', [100 100 600 450])
sizes = [2 0.7 0.2]; colours = {'#2a78d6', '#eb6834', '#1b9e5a'};
for k = 1:3
  v = [1; sizes(k)];
  arrow(2 * v / norm(v), colours{k}, sprintf('ε = %s', num(sizes(k))))
end
arrow([2 0], '#000000', 'first eigenvector')
axis equal, xlim([0 2.5]), ylim([-0.2 2.2]), legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

If $A = S\,3I\,S^{-1}$ then $A = 3I$. Our matrix is not $3I$, so no $S$ exists. It is $3I + N$ with

$$N = \begin{bmatrix}0&1\\0&0\end{bmatrix}, \qquad N^2 = 0 \tag{1}$$

## Compute

```matlab
function s = short(x)
  parts = strsplit(sprintf('%.0E', x), 'E');
  s = sprintf('%sE%d', parts{1}, str2double(parts{2}));
end

for e = [1e-1 1e-4 1e-7]
  S = [1 1; 0 e];
  Si = inv(S);
  fprintf('ε = %s: largest entry of S^-1 = %s\n', short(e), short(max(abs(Si(:)))))
end
```

```text
ε = 1E-1: largest entry of S^-1 = 1E1
ε = 1E-4: largest entry of S^-1 = 1E4
ε = 1E-7: largest entry of S^-1 = 1E7
```

## Check

```matlab
A = [3 1; 0 3];
N = A - 3 * eye(2);
P = N * N;
check(all(P(:) == 0), 'N^2 = 0')
check(size(special_solutions(N), 2) == 1, 'one eigenvector only')
disp('not diagonalisable')
```

```text
not diagonalisable
```

### Answer

Its only eigenvalue is 3 but it keeps one direction: there are not two independent eigenvectors.

## Limits

An arbitrarily small change makes it diagonalisable, but with a nearly singular $S$: the numbers become useless before the theory does.

## Exercises

1. $A^k$ using (1)?
2. Is $\begin{bmatrix}3&1\\0&4\end{bmatrix}$ diagonalisable?

### Solutions

1. $3^kI + k3^{k-1}N$.
2. Yes: distinct eigenvalues.

## Summary

- Defective matrices are limits of nearly parallel eigenvectors.
