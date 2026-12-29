# 12.1 A number that turns by a quarter

**Question.** Which movement of the plane, done twice, turns every arrow to its opposite?

**You need:** 2.3, 3.1. **You get:** the number $i$ as a movement.

## The picture

Multiplying by $-1$ turns an arrow by half a turn. Half of that movement is a quarter turn.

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

% A complex number as a+bi, or a list of them, with at most this many decimals.
function s = cx(z, digits)
  if nargin < 2, digits = 4; end
  if numel(z) > 1
    s = '[';
    for k = 1:numel(z)
      if k > 1, s = [s '  ']; end
      s = [s cx(z(k), digits)];
    end
    s = [s ']'];
    return
  end
  re = num(real(z), digits); im = num(imag(z), digits);
  if strcmp(im, '0'), s = re; return, end
  if strcmp(im, '1'), unit = 'i'; elseif strcmp(im, '-1'), unit = '-i'; else, unit = [im 'i']; end
  if strcmp(re, '0'), s = unit; elseif unit(1) == '-', s = [re unit]; else, s = [re '+' unit]; end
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
J = [0 -1; 1 0];
v = [2; 1];
once = J * v;
twice = J * once;
figure('Position', [100 100 600 600])
arrow(v, '#2a78d6', 'v'), arrow(once, '#eb6834', 'J v'), arrow(twice, '#1b9e5a', 'J J v')
circle(norm(v))
axis equal, xlim([-3 3]), ylim([-3 3]), grid on, legend
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

The quarter turn counterclockwise is

$$J = \begin{bmatrix}0&-1\\1&0\end{bmatrix}, \qquad J^2 = -I \tag{1}$$

No real number $x$ has $x^2 = -1$. A *movement* does. We give it a name, $i$, with

$$i^2 = -1 \tag{2}$$

and we allow the numbers $a + bi$: stretch by $a$, plus a stretch by $b$ of the quarter turn.

## Compute

```matlab
fprintf('J J =\n%s\n', showm(J * J))
fprintf('i * i = %s\n', cx(1i * 1i))
fprintf('i * (2+i) = %s\n', cx(1i * (2 + 1i)))
```

```text
J J =
[ -1   0 ]
[  0  -1 ]
i * i = -1
i * (2+i) = -1+2i
```

## Check

```matlab
check(isequal(J * J, -eye(2)), 'J^2 = -I')
check(abs(1i * (2 + 1i) - complex(once(1), once(2))) < 1e-12, 'i times is J times')
disp('multiplying by i is the quarter turn')
```

```text
multiplying by i is the quarter turn
```

### Answer

The quarter turn: $J^2 = -I$. The clockwise quarter turn does it too.

## Limits

$i$ is not on the number line, so $a + bi < c + di$ has no meaning.

## Exercises

1. What is $i^3$?
2. Which number is the clockwise quarter turn?

### Solutions

1. $-i$.
2. $-i$.

## Summary

- $i$ is the quarter turn; $i^2 = -1$ is two quarter turns.
- $a + bi$ is a movement: stretch, plus stretched quarter turn.
