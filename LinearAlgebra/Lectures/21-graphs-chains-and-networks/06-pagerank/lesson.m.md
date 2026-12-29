# 21.6 PageRank

**Question.** How is a ranking computed when the matrix has a billion rows?

**You need:** 21.5, 13.8. **You get:** the power method on a sparse matrix.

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
rng(15)
n = 200;
links = cell(1, n);
for j = 1:n
  drawn = floor(n * rand(1, 4) .^ 2) + 1;
  drawn = unique(drawn, 'stable');
  links{j} = drawn(drawn ~= j);
end
ranks = ones(n, 1) / n;
change = zeros(1, 60);
for k = 1:60
  following = 0.15 / n * ones(n, 1);
  for j = 1:n
    if isempty(links{j})
      following = following + 0.85 * ranks(j) / n;
      continue
    end
    for i = links{j}
      following(i) = following(i) + 0.85 * ranks(j) / numel(links{j});
    end
  end
  change(k) = sum(abs(following - ranks));
  ranks = following;
end
figure('Position', [100 100 800 450])
semilogy(1:60, change, 'Color', '#2a78d6', 'LineWidth', 2, 'DisplayName', 'change per step'), hold on
semilogy(1:60, 0.85 .^ (1:60), '--', 'Color', '#8c8c8c', 'DisplayName', '0.85^k')
xlabel('step'), legend('Location', 'northeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$r \leftarrow \alpha Lr + \frac{1-\alpha}{n}\mathbf 1 \tag{1}$$

One never forms the full matrix: each page sends its rank along its links. The error falls at least as $\alpha^k$, whatever $n$.

## Compute

```matlab
[top, best] = max(ranks);
fprintf('sum of ranks %s, best page %d, its rank %s\n', num(sum(ranks), 6), best - 1, num(top))
fprintf('average rank %s\n', num(1 / n, 6))
```

```text
sum of ranks 1, best page 0, its rank 0.0563
average rank 0.005
```

## Check

```matlab
check(abs(sum(ranks) - 1) < 1e-9, 'a probability')
check(change(end) < 0.85 ^ 60 * 2, 'fast convergence')
disp('sixty sparse multiplications')
```

```text
sixty sparse multiplications
```

### Answer

By repeating (1), whose cost is the number of links.

## Limits

The damping $\alpha$ is a choice; near 1 the convergence slows and the ranking becomes sensitive.

## Exercises

1. What are pages with no links out?
2. Why the random jump?

### Solutions

1. They would lose rank: spread it over all.
2. To make the steady state unique and reachable.

## Summary

- A huge eigenvector problem solved by multiplication only.
