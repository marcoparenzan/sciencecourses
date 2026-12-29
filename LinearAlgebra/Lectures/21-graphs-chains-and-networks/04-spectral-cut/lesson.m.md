# 21.4 Cutting a graph with an eigenvector

**Question.** How can two communities be found in a network?

**You need:** 21.3. **You get:** the Fiedler vector.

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

% Eigenvalues (largest real part first) and unit eigenvectors, the largest component of each real and positive.
function [w, v] = eig_sorted(A)
  [V, D] = eig(A);
  w = diag(D);
  [~, order] = sortrows([-round(real(w) * 1e9) / 1e9, -imag(w)]);
  w = w(order); v = V(:, order);
  for j = 1:size(v, 2)
    magnitude = abs(v(:, j));
    k = find(magnitude >= max(magnitude) - 1e-9, 1);
    v(:, j) = v(:, j) * (conj(v(k, j)) / abs(v(k, j)));
  end
end
```

```matlab
at = [0 1; 0 -1; 1 0; 0.3 0.2; 3 0; 4 1; 4 -1; 3.7 0.2];
edges = [1 2; 1 4; 2 4; 1 3; 2 3; 3 4; 5 6; 5 7; 6 8; 7 8; 5 8; 6 7; 3 5];
L = zeros(8, 8);
for k = 1:size(edges, 1)
  a = edges(k, 1); b = edges(k, 2);
  L(a, a) = L(a, a) + 1; L(b, b) = L(b, b) + 1; L(a, b) = L(a, b) - 1; L(b, a) = L(b, a) - 1;
end
[w, V] = eig_sorted(L);
fiedler = real(V(:, 7));
figure('Position', [100 100 800 400])
for k = 1:size(edges, 1)
  a = edges(k, 1); b = edges(k, 2);
  plot([at(a, 1) at(b, 1)], [at(a, 2) at(b, 2)], 'Color', '#8c8c8c', 'LineWidth', 1.5), hold on
end
for i = 1:8
  if fiedler(i) > 0, colour = '#2a78d6'; else, colour = '#eb6834'; end
  plot(at(i, 1), at(i, 2), 'o', 'Color', colour, 'MarkerSize', 14)
end
axis equal, xlim([-0.5 4.5]), ylim([-1.5 1.5])
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

The eigenvector of the second smallest eigenvalue minimises $x^\mathsf{T}Lx$ among $x$ with $\sum x = 0$, $|x| = 1$: neighbours get similar values. Its **signs** split the graph where few edges cross.

## Compute

```matlab
fprintf('Fiedler vector %s\n', show(fiedler, 2))
crossing = sum((fiedler(edges(:, 1)) > 0) ~= (fiedler(edges(:, 2)) > 0));
fprintf('edges cut: %d\n', crossing)
```

```text
Fiedler vector [0.38 0.38 0.25 0.38 -0.25 -0.38 -0.38 -0.38]
edges cut: 1
```

## Check

```matlab
check(crossing == 1, 'one bridge')
check(numel(unique(fiedler(1:4) > 0)) == 1, 'the first four together')
disp('two communities')
```

```text
two communities
```

### Answer

By the signs of the second eigenvector of the Laplacian.

## Limits

The cut tends to be balanced but is a heuristic: the best cut is a hard combinatorial problem.

## Exercises

1. More than two groups?
2. Sign of the whole eigenvector?

### Solutions

1. Use several eigenvectors.
2. Arbitrary: only the split matters.

## Summary

- Smooth eigenvectors draw the natural borders.
