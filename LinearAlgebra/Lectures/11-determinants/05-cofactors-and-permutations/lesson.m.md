# 11.5 Cofactors and the permutation formula

**Question.** Is there a formula for the determinant without any division?

**You need:** 11.3. **You get:** the expansion by cofactors and the sum over permutations.

## The picture

The six terms of a 3×3 determinant pick one entry from each row and column:

```matlab
% Helpers of this lesson
function check(condition, what)
  if ~condition, error('check failed: %s', what); end
end

% A number as 1.23E-4, with at most two decimals.
function s = sci(x)
  parts = strsplit(sprintf('%.2E', x), 'E');
  s = sprintf('%sE%+d', regexprep(parts{1}, '\.?0+$', ''), str2double(parts{2}));
end
```

```matlab
perms_list = [1 2 3; 2 3 1; 3 1 2; 1 3 2; 3 2 1; 2 1 3];
figure('Position', [100 100 1200 600])
for k = 1:6
  subplot(2, 3, k)
  cells = zeros(3);
  for i = 1:3
    if k <= 3, cells(i, perms_list(k, i)) = 1; else, cells(i, perms_list(k, i)) = -1; end
  end
  imagesc([0.5 2.5], [0.5 2.5], flipud(cells)), axis xy, caxis([-2 2]), colormap('viridis')
  if k <= 3, title('+'), else, title('-'), end
end
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$\det A = \sum_{\sigma} \operatorname{sign}(\sigma)\, a_{1\sigma(1)}a_{2\sigma(2)}\cdots a_{n\sigma(n)} \tag{1}$$

$n!$ terms. Grouping them by the first row gives the **cofactor expansion**:

$$\det A = \sum_j (-1)^{1+j} a_{1j}\det M_{1j} \tag{2}$$

where $M_{1j}$ is $A$ without row 1 and column $j$.

## Compute

```matlab
function total = cofactor(m)
  n = size(m, 1);
  if n == 1, total = m(1, 1); return, end
  total = 0;
  for j = 1:n
    minor = m(2:n, [1:j-1, j+1:n]);
    total = total + (-1)^(j - 1) * m(1, j) * cofactor(minor);
  end
end

A = [1 2 1; 3 8 1; 0 4 1];
total = 0;
for k = 1:6
  if k <= 3, s = 1; else, s = -1; end
  total = total + s * A(1, perms_list(k, 1)) * A(2, perms_list(k, 2)) * A(3, perms_list(k, 3));
end
fprintf('six terms: %d, cofactors: %d\n', total, cofactor(A))
for n = 5:5:20
  fprintf('n = %2d: %s terms\n', n, sci(prod(1:n)))
end
```

```text
six terms: 10, cofactors: 10
n =  5: 1.2E+2 terms
n = 10: 3.63E+6 terms
n = 15: 1.31E+12 terms
n = 20: 2.43E+18 terms
```

## Check

```matlab
check(total == 10 && cofactor(A) == 10, '10')
disp('agrees with elimination')
```

```text
agrees with elimination
```

### Answer

Yes, (1), but with $n!$ terms it is useless for computing beyond small sizes.

## Limits

$20! \approx 2.4\cdot10^{18}$: years of computing, against a few thousand operations by elimination.

## Exercises

1. Which row should one expand along?
2. Does (1) show that integer matrices have integer determinants?

### Solutions

1. Any; choose one with many zeros (with the right signs).
2. Yes.

## Summary

- Permutations define it; elimination computes it.
