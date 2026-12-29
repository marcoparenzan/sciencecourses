# 4.4 One solution, none, or infinitely many

**Question.** Can a linear system have exactly two solutions?

**You need:** 4.1, 4.2. **You get:** the only three possibilities.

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
t = linspace(-1, 4);

function panel(k, t, second, name)
  subplot(1, 3, k)
  plot(t, 2 - t, 'Color', '#2a78d6', 'LineWidth', 4), hold on
  plot(t, second, 'Color', '#eb6834', 'LineWidth', 2)
  grid on, axis equal, xlim([-1 4]), ylim([-2 4]), title(name)
end

figure('Position', [100 100 1200 400])
panel(1, t, t, 'one')
panel(2, t, 2.5 - t, 'none')
panel(3, t, 2 - t, 'infinitely many')
```

![Figure 1](lesson.m_images/cell-003-1.png)

Blue is $x + y = 2$ in all three. The orange line crosses it, runs beside it, or lies on it.

## Equations

Suppose $u$ and $v$ both solve $Ax = b$. Then for every $t$

$$A\big(u + t(v - u)\big) = b + t(b - b) = b \tag{1}$$

So **two solutions give a whole line of them**. A linear system has 0, 1 or infinitely many solutions.

## Compute

The reduced row echelon form of $[A \mid b]$ tells which case we are in: a pivot in the last column means $0 = 1$.

```matlab
function classify(A, b)
  [R, pivots] = rref([A b]);
  if any(pivots == 3), verdict = 'none';
  elseif numel(pivots) == 2, verdict = 'one';
  else, verdict = 'infinitely many';
  end
  fprintf('%s  -> %s\n', showm(R), verdict)
end

classify([1 1; -1 1], [2; 0])
classify([1 1; 2 2], [2; 5])
classify([1 1; 2 2], [2; 4])
```

```text
[ 1  0  1 ]
[ 0  1  1 ]  -> one
[ 1  1  0 ]
[ 0  0  1 ]  -> none
[ 1  1  2 ]
[ 0  0  0 ]  -> infinitely many
```

## Check

Two solutions of the third system, and the line through them:

```matlab
M = [1 1; 2 2];
u = [2; 0]; v = [0; 2];
for s = [-3 0.5 7]
  p = u + s * (v - u);
  fprintf('%s gives %s\n', show(p), show(M * p))
  check(isequal(M * p, [2; 4]), 'still a solution')
end
```

```text
[8.0000 -6.0000] gives [2.0000 4.0000]
[1.0000 1.0000] gives [2.0000 4.0000]
[-12.0000 14.0000] gives [2.0000 4.0000]
```

### Answer

No. With two, every point of the line through them solves it too.

## Limits

This is special to linear equations: $x^2 = 4$ has exactly two solutions.

## Exercises

1. How many solutions has $x + y + z = 1$, $x + y + z = 2$?
2. Can $Ax = 0$ have none?

### Solutions

1. None: two parallel planes.
2. No: $x = 0$ always solves it.

## Summary

- 0, 1 or infinitely many.
- A pivot in the column of $b$: none. A free unknown: infinitely many.
