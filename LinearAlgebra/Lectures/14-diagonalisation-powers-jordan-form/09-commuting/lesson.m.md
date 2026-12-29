# 14.9 Maps that commute share eigenvectors

**Question.** If $AB = BA$ and $A$ has distinct eigenvalues, what are the eigenvectors of $B$?

**You need:** 14.1. **You get:** simultaneous diagonalisation.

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

% An arrow in the plane from start to start + v.
function arrow(v, color, label, start, width)
  if nargin < 3, label = ''; end
  if nargin < 4, start = [0 0]; end
  if nargin < 5, width = 2; end
  quiver(start(1), start(2), v(1), v(2), 0, 'Color', color, 'LineWidth', width, 'DisplayName', label);
  hold on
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

function circle(radius, centre, color, width)
  if nargin < 1, radius = 1; end
  if nargin < 2, centre = [0 0]; end
  if nargin < 3, color = '#8c8c8c'; end
  if nargin < 4, width = 1; end
  t = linspace(0, 2 * pi, 241);
  plot(centre(1) + radius * cos(t), centre(2) + radius * sin(t), 'Color', color, 'LineWidth', width); hold on
end
```

```matlab
A = [2 1; 1 2]; B = [0 1; 1 0];
s = sqrt(0.5);
figure('Position', [100 100 600 600])
circle()
arrow([3*s 3*s], '#2a78d6', 'A: 3, B: 1'), arrow([s -s], '#eb6834', 'A: 1, B: -1')
axis equal, xlim([-1.5 2.8]), ylim([-1.5 2.8]), legend('Location', 'northwest'), title('one basis for both')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

If $Ax = \lambda x$ and $AB = BA$, then

$$A(Bx) = B(Ax) = \lambda (Bx) \tag{1}$$

so $Bx$ is in the eigenspace of $\lambda$. When that is a line, $Bx = \mu x$: $x$ is an eigenvector of $B$ too.

## Compute

```matlab
S = [1 1; 1 -1];
fprintf('S^-1 A S =\n%s\n', showm(inv(S) * A * S))
fprintf('S^-1 B S =\n%s\n', showm(inv(S) * B * S))
```

```text
S^-1 A S =
[ 3  0 ]
[ 0  1 ]
S^-1 B S =
[ 1   0 ]
[ 0  -1 ]
```

## Check

```matlab
C = A * B - B * A;
check(all(C(:) == 0), 'commute')
D = inv(S) * B * S;
check(abs(D(1, 2)) < 1e-12, 'diagonal together')
disp('common eigenvectors')
```

```text
common eigenvectors
```

### Answer

The same ones as $A$.

## Limits

With repeated eigenvalues, one must choose the basis inside the eigenspace: $I$ commutes with everything.

## Exercises

1. Do two rotations of the plane commute?
2. Common eigenvectors of them?

### Solutions

1. Yes.
2. $(1, \mp i)$.

## Summary

- Commuting diagonalisable maps have a common eigenbasis. Quantum mechanics rests on this (23.8).
