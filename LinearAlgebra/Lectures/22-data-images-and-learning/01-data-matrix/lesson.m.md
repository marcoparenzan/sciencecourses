# 22.1 A data set is a matrix

**Question.** Five students, three marks each: what are the two readings of the table?

**You need:** 4.1. **You get:** rows as points, columns as variables.

## The picture

```matlab
% Helpers of this lesson
function check(condition, what)
  if ~condition, error('check failed: %s', what); end
end

% A number with at most this many decimals.
function s = num(x, digits)
  if nargin < 2, digits = 4; end
  s = sprintf('%.*f', digits, x * (1 + 4 * eps));     % ties go away from zero, as in the C# lessons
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
```

```matlab
X = [8 7 6; 6 6 5; 9 9 8; 5 4 5; 7 7 6];
figure('Position', [100 100 700 600])
space(10, 20, -55)
for i = 1:5
  plot3(X(i, 1), X(i, 2), X(i, 3), 'o', 'Color', '#2a78d6', 'MarkerSize', 8), hold on
end
title('five students as points in the space of marks')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$X \in \mathbb{R}^{n\times p}: \quad \text{row } i = \text{one observation}, \quad \text{column } j = \text{one variable} \tag{1}$$

Rows: $n$ points in $\mathbb{R}^p$. Columns: $p$ arrows in $\mathbb{R}^n$. Centring subtracts the mean of each column.

## Compute

```matlab
means = mean(X);
centred = X - means;
fprintf('means %s\n', show(means, 2))
fprintf('centred =\n%s\n', showm(centred))
fprintf('rank %d\n', rank(centred))
```

```text
means [7 6.6 6]
centred =
[  1   0.4   0 ]
[ -1  -0.6  -1 ]
[  2   2.4   2 ]
[ -2  -2.6  -1 ]
[  0   0.4   0 ]
rank 3
```

## Check

```matlab
for j = 1:3, check(abs(sum(centred(:, j))) < 1e-9, 'columns sum to zero'), end
disp('centred data')
```

```text
centred data
```

### Answer

As five points in the space of subjects, or as three arrows in the space of students.

## Limits

The marks are invented. Variables in different units need rescaling before comparing.

## Exercises

1. Largest possible rank after centring $n$ points?
2. What does an angle between centred columns measure?

### Solutions

1. $\min(n-1, p)$.
2. Their correlation (22.2).

## Summary

- One table, two geometries.
