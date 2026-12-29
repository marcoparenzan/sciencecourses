# 11.4 Computing by elimination

**Question.** What is the determinant of the matrix of 5.2?

**You need:** 11.3, 5.6. **You get:** the practical way.

## The picture

Elimination is a sequence of shears; they keep volumes:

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

% 3-D axes: a box of half side radius, seen from this direction.
function space(radius, elevation, azimuth)
  hold on
  view(azimuth + 90, elevation);
  xlim(radius * 4 / 3 * [-1 1]); ylim(radius * 4 / 3 * [-1 1]); zlim(radius * [-1 1]);
  grid on
end
```

```matlab
A = [1 2 1; 3 8 1; 0 4 1];
U = [1 2 1; 0 2 -2; 0 0 5];

function box_of(M)
  for i = 0:7
    for bit = [1 2 4]
      if bitand(i, bit) == 0
        j = i + bit;
        p = M * [mod(i, 2); mod(floor(i / 2), 2); mod(floor(i / 4), 2)];
        q = M * [mod(j, 2); mod(floor(j / 2), 2); mod(floor(j / 4), 2)];
        plot3([p(1) q(1)], [p(2) q(2)], [p(3) q(3)], 'Color', '#2a78d6', 'LineWidth', 1.5), hold on
      end
    end
  end
end

figure('Position', [100 100 1200 500])
subplot(1, 2, 1), space(10, 18, -55), box_of(A), title('box on the columns of A')
subplot(1, 2, 2), space(10, 18, -55), box_of(U), title('box on the columns of U')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

With $PA = LU$ and $\det L = 1$:

$$\det A = \pm \prod_i u_{ii} \tag{1}$$

the sign given by the number of row exchanges. A triangular matrix has the product of its diagonal as determinant.

## Compute

```matlab
fprintf('pivots: %d, %d, %d, product %d\n', U(1, 1), U(2, 2), U(3, 3), U(1, 1) * U(2, 2) * U(3, 3))
fprintf('Det(A) = %s\n', num(det(A)))
```

```text
pivots: 1, 2, 5, product 10
Det(A) = 10
```

## Check

```matlab
c0 = A(:, 1); c1 = A(:, 2); c2 = A(:, 3);
n = cross(c1, c2);
fprintf('triple product: %d\n', dot(c0, n))
check(dot(c0, n) == 10 && abs(det(A) - 10) < 1e-12, '10')
```

```text
triple product: 10
```

### Answer

10, the product of the pivots.

## Limits

The determinant over- or underflows easily for large matrices; use the sum of the logarithms of the pivots. It is not a test of near singularity (4.8).

## Exercises

1. What if a pivot is zero and no exchange helps?
2. $\det$ after exchanging two rows of $A$?

### Solutions

1. $\det A = 0$.
2. $-10$.

## Summary

- Eliminate, multiply the pivots, mind the sign.
