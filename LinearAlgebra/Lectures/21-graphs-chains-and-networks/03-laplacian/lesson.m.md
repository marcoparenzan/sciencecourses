# 21.3 The graph Laplacian

**Question.** What do the eigenvalues of $A^\mathsf{T}A$ say about a graph?

**You need:** 21.1, 16.8. **You get:** connectivity from the spectrum.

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
```

```matlab
function L = laplacian(edges, n)
  L = zeros(n, n);
  for k = 1:size(edges, 1)
    a = edges(k, 1); b = edges(k, 2);
    L(a, a) = L(a, a) + 1; L(b, b) = L(b, b) + 1; L(a, b) = L(a, b) - 1; L(b, a) = L(b, a) - 1;
  end
end

n = 12;
path_edges = [(1:n - 1)' (2:n)'];
cycle_edges = [path_edges; n 1];
split_edges = path_edges(path_edges(:, 1) ~= 6, :);
names = {'path', 'cycle', 'two pieces'};
graphs = {path_edges, cycle_edges, split_edges};
colours = {'#2a78d6', '#eb6834', '#1b9e5a'};
figure('Position', [100 100 800 450])
for k = 1:3
  plot(0:n - 1, sort(eig(laplacian(graphs{k}, n))), 'o-', 'Color', colours{k}, 'DisplayName', names{k}), hold on
end
xlabel('index'), ylabel('eigenvalue'), legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$x^\mathsf{T}Lx = \sum_{\text{edges}} (x_a - x_b)^2 \ge 0 \tag{1}$$

The multiplicity of the eigenvalue 0 is the number of **pieces**. The second smallest eigenvalue measures how well connected the graph is.

## Compute

```matlab
for k = 1:3
  w = sort(eig(laplacian(graphs{k}, n)));
  fprintf('%-10s zeros %d, second smallest %s\n', names{k}, sum(abs(w) < 1e-9), num(w(2)))
end
```

```text
path       zeros 1, second smallest 0.0681
cycle      zeros 1, second smallest 0.2679
two pieces zeros 2, second smallest 0
```

## Check

```matlab
check(sum(abs(eig(laplacian(split_edges, n))) < 1e-9) == 2, 'two pieces')
w_cycle = sort(eig(laplacian(cycle_edges, n)));
w_path = sort(eig(laplacian(path_edges, n)));
check(w_cycle(2) > w_path(2), 'the cycle is better connected')
disp('zero counts the pieces')
```

```text
zero counts the pieces
```

### Answer

How many pieces it has, and how tightly each hangs together.

## Limits

Different graphs can have the same spectrum.

## Exercises

1. $L$ times the constant vector?
2. $\operatorname{tr}L$?

### Solutions

1. 0.
2. Twice the number of edges.

## Summary

- The Laplacian is the second difference on a graph.
