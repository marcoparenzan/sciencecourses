# 7.4 All solutions: one particular plus the null space

**Question.** Write **all** solutions of $Ax = (1,5,6)$ for the matrix of 7.3.

**You need:** 7.2, 7.3. **You get:** the complete solution.

## The picture

In two unknowns, $x + 2y = 4$:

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

% A basis of the null space: one column for each free variable, which is 1 while the other free ones are 0.
function N = special_solutions(A)
  [R, pivots] = rref(A);
  free = [];
  for c = 1:size(A, 2)
    if ~any(pivots == c), free = [free c]; end
  end
  N = zeros(size(A, 2), numel(free));
  for k = 1:numel(free)
    N(free(k), k) = 1;
    for i = 1:numel(pivots), N(pivots(i), k) = -R(i, free(k)); end
  end
end
```

```matlab
t = linspace(-4, 6);
figure
plot(t, -t / 2, 'Color', '#8c8c8c', 'LineWidth', 2, 'DisplayName', 'x + 2y = 0, the null space'), hold on
plot(t, (4 - t) / 2, 'Color', '#2a78d6', 'LineWidth', 2, 'DisplayName', 'x + 2y = 4, all solutions')
arrow([4 0], '#eb6834', 'one particular solution')
arrow([-2 1], '#000000', 'plus a null vector', [4 0])
grid on, axis equal, xlim([-4 6]), ylim([-3 4]), legend('Location', 'northeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$x = x_p + x_n, \qquad A x_p = b, \quad x_n \in N(A) \tag{1}$$

The solutions are the null space **shifted** by one solution. For $x_p$ set the free variables to zero.

## Compute

```matlab
A = [1 2 2 2; 2 4 6 8; 3 6 8 10];
b = [1; 5; 6];
[R, pivots] = rref([A b]);
fprintf('%s\n', showm(R))
particular = zeros(4, 1);
for i = 1:numel(pivots), particular(pivots(i)) = R(i, 5); end
N = special_solutions(A);
fprintf('particular: %s\n', show(particular, 2))
fprintf('null space:\n%s\n', showm(N))
```

```text
[ 1  2  0  -2   -2 ]
[ 0  0  1   2  1.5 ]
[ 0  0  0   0    0 ]
particular: [-2 0 1.5 0]
null space:
[ -2   2 ]
[  1   0 ]
[  0  -2 ]
[  0   1 ]
```

## Check

```matlab
rng(8)
for k = 1:100
  s = randn; u = randn;
  x = particular + s * N(:, 1) + u * N(:, 2);
  check(norm(A * x - b) < 1e-10, 'a solution')
end
check(norm(particular - [-2; 0; 1.5; 0]) < 1e-12, 'particular')
disp('100 random members all solve the system')
```

```text
100 random members all solve the system
```

### Answer

$x = (-2, 0, 1.5, 0) + s(-2,1,0,0) + u(2,0,-2,1)$.

## Limits

There are solutions only if $b_3 = b_1 + b_2$ here, because row 3 is row 1 plus row 2.

## Exercises

1. Is the particular solution unique?
2. When is the solution unique?

### Solutions

1. No: any solution can play the role.
2. When $N(A) = \{0\}$ and $b \in C(A)$.

## Summary

- Complete solution = one solution + the null space.
- The set is a flat, not necessarily through the origin.
