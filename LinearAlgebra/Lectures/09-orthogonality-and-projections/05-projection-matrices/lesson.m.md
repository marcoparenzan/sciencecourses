# 9.5 Projection matrices

**Question.** $\begin{bmatrix}1&1\\0&0\end{bmatrix}$ satisfies $P^2 = P$. Is it the closest-point projection?

**You need:** 9.4. **You get:** orthogonal and oblique projections told apart.

## The picture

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
```

```matlab
oblique = [1 1; 0 0];
straight = [1 0; 0 0];
figure('Position', [100 100 1000 400])
matrices = {straight, oblique}; names = {'orthogonal', 'oblique'};
points = [1 3 -1 2; 2 1 1.5 -1];
for k = 1:2
  subplot(1, 2, k)
  plot([-2 5], [0 0], 'Color', '#000000', 'LineWidth', 1), hold on
  for v = points
    s = matrices{k} * v;
    plot([v(1) s(1)], [v(2) s(2)], 'Color', '#8c8c8c', 'LineWidth', 1)
    plot(v(1), v(2), 'o', 'Color', '#2a78d6'), plot(s(1), s(2), 'o', 'Color', '#eb6834')
  end
  grid on, axis equal, xlim([-2 5]), ylim([-2 3]), title(names{k})
end
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$P^2 = P \quad (\text{projection}), \qquad P^\mathsf{T} = P \quad (\text{orthogonal}) \tag{1}$$

The eigenvalues are only 0 and 1, and the rank equals the trace. $I - P$ is the projection onto what $P$ discards.

## Compute

```matlab
function s = yes_no(value)
  if value, s = 'True'; else, s = 'False'; end
end

matrices = {straight, oblique};
for k = 1:2
  P = matrices{k};
  fprintf('%s\n  P^2 = P: %s, symmetric: %s, rank %d, trace %d\n', showm(P), yes_no(isequal(P * P, P)), yes_no(isequal(P', P)), rank(P), trace(P))
end
```

```text
[ 1  0 ]
[ 0  0 ]
  P^2 = P: True, symmetric: True, rank 1, trace 1
[ 1  1 ]
[ 0  0 ]
  P^2 = P: True, symmetric: False, rank 1, trace 1
```

## Check

The oblique one does not give the closest point:

```matlab
v = [1; 2];
near = norm(v - straight * v);
far = norm(v - oblique * v);
fprintf('distances: %s and %s\n', num(near), num(far))
check(near < far && isequal(oblique * oblique, oblique), 'a projection, but not the closest')
```

```text
distances: 2 and 2.8284
```

### Answer

No: it projects onto the $x$ axis along a slanted direction. It is not symmetric.

## Limits

In the rest of the course "projection" means orthogonal unless said otherwise.

## Exercises

1. Show that $(I-P)^2 = I - P$.
2. What is $\det P$ for $P \neq I$?

### Solutions

1. $I - 2P + P^2 = I - P$.
2. 0.

## Summary

- $P^2 = P$ is a projection; with $P^\mathsf{T} = P$ it is orthogonal.
