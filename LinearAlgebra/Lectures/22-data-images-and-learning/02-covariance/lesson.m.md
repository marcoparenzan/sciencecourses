# 22.2 Covariance

**Question.** Do height and weight go together, and how strongly?

**You need:** 22.1, 16.4. **You get:** the covariance matrix as an ellipse.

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

% Eigenvalues (largest real part first) and unit eigenvectors, the largest component of each real and positive.
function [w, v] = eig_sorted(A)
  [V, D] = eig(A);
  w = diag(D);
  [~, order] = sortrows([-round(real(w) * 1e9) / 1e9, -imag(w)]);
  w = w(order); v = V(:, order);
  for j = 1:size(v, 2)
    magnitude = abs(v(:, j));
    k = find(magnitude >= max(magnitude) - 1e-9, 1);
    v(:, j) = v(:, j) * (conj(v(k, j)) / abs(v(k, j)));
  end
end
```

```matlab
rng(16)
data = zeros(300, 2);
for i = 1:300
  h = 170 + 8 * randn();
  data(i, :) = [h, 68 + 0.8 * (h - 170) + 5 * randn()];
end
middle = mean(data);
X = data - middle;
C = X' * X / 299;
[w, Q] = eig_sorted(C);
w = real(w); Q = real(Q);
t = linspace(0, 2 * pi, 200);
ellipse = Q * [2 * sqrt(w(1)) * cos(t); 2 * sqrt(w(2)) * sin(t)];
figure('Position', [100 100 600 600])
plot(data(:, 1), data(:, 2), 'o', 'Color', '#8c8c8c', 'MarkerSize', 3), hold on
plot(middle(1) + ellipse(1, :), middle(2) + ellipse(2, :), 'Color', '#2a78d6', 'LineWidth', 2, 'DisplayName', 'two standard deviations')
xlabel('height, cm'), ylabel('weight, kg'), legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

With $X$ centred,

$$C = \frac{X^\mathsf{T}X}{n - 1}, \qquad r = \frac{C_{12}}{\sqrt{C_{11}C_{22}}} \tag{1}$$

$C$ is symmetric and positive semidefinite; its eigenvectors are the axes of the cloud.

## Compute

```matlab
r = C(1, 2) / sqrt(C(1, 1) * C(2, 2));
fprintf('C =\n%s\n', showm(C, 2))
fprintf('correlation %s\n', num(r, 3))
```

```text
C =
[ 67.35  50.63 ]
[ 50.63   59.7 ]
correlation 0.799
```

## Check

```matlab
check(w(2) > 0, 'positive definite')
check(r > 0.7 && r < 0.85, 'strong positive, near the value built in')
disp('they go together')
```

```text
they go together
```

### Answer

Yes: the correlation is about 0.8, the cosine of the angle between the centred columns.

## Limits

Invented data. Correlation sees straight-line association only, and says nothing about causes.

## Exercises

1. $C$ for independent variables?
2. Correlation if weight is in pounds?

### Solutions

1. Nearly diagonal.
2. Unchanged.

## Summary

- Covariance is the shape of the cloud.
