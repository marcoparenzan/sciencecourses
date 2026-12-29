# 14.6 Jordan form

**Question.** What is the simplest matrix of $\begin{bmatrix}5&-1\\4&1\end{bmatrix}$ in a suitable basis?

**You need:** 14.5. **You get:** chains and Jordan blocks.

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
```

```matlab
A = [5 -1; 4 1];
v = [1; 2]; g = [1; 1];
figure('Position', [100 100 600 600])
arrow(v, '#2a78d6', 'v, eigenvector'), arrow(g, '#eb6834', 'g')
arrow(A * g, '#1b9e5a', 'A g = 3 g + v')
axis equal, xlim([0 5]), ylim([0 5]), grid on, legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

The only eigenvalue is 3, with one eigenvector $v$. Find a second vector $g$ with

$$(A - 3I)g = v \tag{1}$$

Then $Av = 3v$, $Ag = 3g + v$: in the basis $v, g$

$$S^{-1}AS = \begin{bmatrix}3&1\\0&3\end{bmatrix} \tag{2}$$

**Every** square matrix is similar to a diagonal of such blocks, over the complex numbers.

## Compute

```matlab
S = [v g];
Jf = inv(S) * A * S;
fprintf('S^-1 A S =\n%s\n', showm(Jf))
```

```text
S^-1 A S =
[ 3  1 ]
[ 0  3 ]
```

## Check

```matlab
check(max(max(abs(Jf - [3 1; 0 3]))) < 1e-12, 'Jordan block')
disp('one block of size 2')
```

```text
one block of size 2
```

### Answer

$\begin{bmatrix}3&1\\0&3\end{bmatrix}$: one Jordan block, with $v = (1,2)$ and $g = (1,1)$.

## Limits

The Jordan form is for thinking, not computing: a tiny perturbation changes its blocks.

## Exercises

1. Blocks of a diagonalisable matrix?
2. Is (1) solved by one $g$ only?

### Solutions

1. All of size 1.
2. No: add any multiple of $v$.

## Summary

- Missing eigenvectors are replaced by chains: ones above the diagonal.
