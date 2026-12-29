# 17.9 Polar decomposition

**Question.** What is the closest rotation to $\begin{bmatrix}1&1\\0&1\end{bmatrix}$?

**You need:** 17.3, 12.5. **You get:** $A = QP$, the matrix version of $re^{i\theta}$.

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

% Thin SVD with a fixed choice of signs: the largest component of each left singular vector is positive.
function [U, s, V] = svd_signed(A)
  [U, D, V] = svd(A, 'econ');
  s = diag(D)';
  for j = 1:numel(s)
    sizes = abs(U(:, j));
    lead = find(sizes >= max(sizes) - 1e-9, 1);
    if U(lead, j) < 0
      U(:, j) = -U(:, j);
      V(:, j) = -V(:, j);
    end
  end
end
```

```matlab
A = [1 1; 0 1];
[U, S, V] = svd_signed(A);
Q = U * V';
P = V * diag(S) * V';
square = [0 1 1 0; 0 0 1 1];
figure('Position', [100 100 600 600])
matrices = {eye(2), P, A};
colours = {'#8c8c8c', '#2a78d6', '#eb6834'};
names = {'square', 'P: stretched', 'Q P: then turned'};
for k = 1:3
  image_of = matrices{k} * square;
  fill(image_of(1, :), image_of(2, :), colours{k}, 'FaceAlpha', 0.3, 'DisplayName', names{k}), hold on
end
axis equal, grid on, legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$A = U\Sigma V^\mathsf{T} = \underbrace{(UV^\mathsf{T})}_{Q}\ \underbrace{(V\Sigma V^\mathsf{T})}_{P} \tag{1}$$

$Q$ orthogonal, $P = \sqrt{A^\mathsf{T}A}$ symmetric and not negative. $Q$ is the orthogonal matrix closest to $A$.

## Compute

```matlab
fprintf('Q =\n%s\n', showm(Q))
fprintf('P =\n%s\n', showm(P))
fprintf('turn of Q: %s degrees\n', num(atan2d(Q(2, 1), Q(1, 1)), 2))
```

```text
Q =
[  0.8944  0.4472 ]
[ -0.4472  0.8944 ]
P =
[ 0.8944  0.4472 ]
[ 0.4472  1.3416 ]
turn of Q: -26.57 degrees
```

## Check

```matlab
check(max(max(abs(Q * P - A))) < 1e-9, 'A = QP')
[E, W] = eig(A' * A);
root = E * diag(sqrt(diag(W))) * E';
check(max(max(abs(root - P))) < 1e-9, 'P = sqrt(A^T A)')
check(abs(atan2d(Q(2, 1), Q(1, 1)) + atand(0.5)) < 1e-9, 'turn of -26.57')
disp('closest rotation')
```

```text
closest rotation
```

### Answer

The turn by $-\arctan\tfrac12 \approx -26.57^\circ$.

## Limits

If $\det A < 0$, $Q$ contains a mirror.

## Exercises

1. Polar decomposition of a positive definite matrix?
2. For the complex number $z$?

### Solutions

1. $Q = I$.
2. $e^{i\arg z}\cdot|z|$.

## Summary

- Any matrix is a symmetric stretch followed by a rotation or mirror.
