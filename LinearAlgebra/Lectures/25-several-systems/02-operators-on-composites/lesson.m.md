# 25.2 Operators on composite systems

**Question.** How does one write "apply $X$ to the first qubit only"?

**You need:** 25.1. **You get:** Kronecker products of matrices.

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
X = [0 1; 1 0];
H = [1 1; 1 -1];
I2 = eye(2);
names = {'X ⊗ I', 'I ⊗ X', 'H ⊗ H'};
matrices = {kron(X, I2), kron(I2, X), kron(H, H)};
figure('Position', [100 100 1000 350])
for k = 1:3
  subplot(1, 3, k)
  imagesc([0.5 3.5], [0.5 3.5], flipud(matrices{k})), axis xy, caxis([-1 1]), colormap('viridis'), axis equal
  title(names{k})
end
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$(A\otimes B)(a\otimes b) = (Aa)\otimes(Bb), \qquad (A\otimes B)(C\otimes D) = AC\otimes BD \tag{1}$$

"On the first only" is $A\otimes I$; on the second $I\otimes B$. They always commute.

## Compute

```matlab
fprintf('X ⊗ I =\n%s\n', showm(kron(X, I2)))
moved = kron(X, I2) * [1; 0; 0; 0];
fprintf('(X ⊗ I)|00> = %s\n', show(moved, 0))
```

```text
X ⊗ I =
[ 0  0  1  0 ]
[ 0  0  0  1 ]
[ 1  0  0  0 ]
[ 0  1  0  0 ]
(X ⊗ I)|00> = [0 0 1 0]
```

## Check

```matlab
check(isequal(moved, [0; 0; 1; 0]), '|10>')
left = kron(X, I2) * kron(I2, H);
right = kron(I2, H) * kron(X, I2);
check(all(all(left - right == 0)) && all(all(left - kron(X, H) == 0)), 'they commute')
disp('X ⊗ I')
```

```text
X ⊗ I
```

### Answer

As the $4\times4$ matrix $X\otimes I$.

## Limits

A two-qubit gate like CNOT is not of the form $A\otimes B$.

## Exercises

1. $\operatorname{tr}(A\otimes B)$?
2. Eigenvalues of $Z\otimes Z$?

### Solutions

1. $\operatorname{tr}A\,\operatorname{tr}B$.
2. $1, -1, -1, 1$.

## Summary

- Local operations are $A\otimes I$ and $I\otimes B$.
