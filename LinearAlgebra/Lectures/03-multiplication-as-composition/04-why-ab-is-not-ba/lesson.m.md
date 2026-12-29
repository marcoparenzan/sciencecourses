# 3.4 Why AB is not BA

**Question.** Turn by $90°$ and then mirror on the $x$ axis, or mirror first and then turn: is it the same?

**You need:** 2.3, 2.4, 3.1. **You get:** that order is part of a product, and how to see it.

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
R = [0 -1; 1 0];
F = [1 0; 0 -1];
fx = [0 1 1 0.4 0.4 0];
fy = [0 0 0.4 0.4 2 2];
function shape(M, color, fx, fy)
  p = M * [fx; fy];
  fill(p(1, :), p(2, :), color, 'FaceAlpha', 0.6); hold on
end

figure('Position', [100 100 1200 400])
subplot(1, 3, 1), shape(eye(2), '#8c8c8c', fx, fy), axis equal, xlim([-2.5 2.5]), ylim([-2.5 2.5]), grid on, title('start')
subplot(1, 3, 2), shape(F * R, '#2a78d6', fx, fy), axis equal, xlim([-2.5 2.5]), ylim([-2.5 2.5]), grid on, title('turn, then mirror (FR)')
subplot(1, 3, 3), shape(R * F, '#eb6834', fx, fy), axis equal, xlim([-2.5 2.5]), ylim([-2.5 2.5]), grid on, title('mirror, then turn (RF)')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$AB \neq BA \quad \text{in general} \tag{1}$$

The **commutator** $[A, B] = AB - BA$ measures the difference; it is zero exactly when the two commute. It returns in quantum mechanics as the source of uncertainty (23.8).

## Compute

```matlab
FR = F * R;
RF = R * F;
fprintf('F R =\n%s\n', showm(FR))
fprintf('R F =\n%s\n', showm(RF))
```

```text
F R =
[  0  -1 ]
[ -1   0 ]
R F =
[ 0  1 ]
[ 1  0 ]
```

Some pairs do commute:

```matlab
function M = rotation(d), M = [cosd(d) -sind(d); sind(d) cosd(d)]; end
ab = rotation(20) * rotation(50);
ba = rotation(50) * rotation(20);
fprintf('%s\n', showm(ab))
fprintf('%s\n', showm(ba))
```

```text
[  0.342  -0.9397 ]
[ 0.9397    0.342 ]
[  0.342  -0.9397 ]
[ 0.9397    0.342 ]
```

## Check

```matlab
check(~isequal(FR, RF), 'F R differs from R F')
check(max(abs(ab(:) - ba(:))) < 1e-12, 'plane rotations commute')
fprintf('det FR = %s, det RF = %s\n', num(det(FR)), num(det(RF)))
```

```text
det FR = -1, det RF = -1
```

### Answer

No. One gives the mirror on the line $y = -x$, the other the mirror on $y = x$.

## Limits

Equal determinants do not mean equal matrices: here both are $-1$.

## Exercises

1. Do two stretches along the axes commute?
2. Does every matrix commute with $2I$?

### Solutions

1. Yes: diagonal matrices commute.
2. Yes: scaling before or after is the same.

## Summary

- The order of a product is the order of the movements.
- Plane rotations commute, as do diagonal matrices; most pairs do not.
