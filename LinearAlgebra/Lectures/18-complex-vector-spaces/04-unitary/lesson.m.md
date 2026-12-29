# 18.4 Unitary matrices

**Question.** Which complex matrices keep all lengths?

**You need:** 18.2, 10.2. **You get:** the complex rotations.

## The picture

The eigenvalues of a unitary matrix lie on the unit circle.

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

% A complex matrix, one row per line, with the columns aligned.
function s = showmc(A, digits)
  if nargin < 2, digits = 4; end
  width = zeros(1, size(A, 2));
  for i = 1:size(A, 1)
    for j = 1:size(A, 2), width(j) = max(width(j), length(cx(A(i, j), digits))); end
  end
  s = '';
  for i = 1:size(A, 1)
    if i > 1, s = [s sprintf('\n')]; end
    s = [s '['];
    for j = 1:size(A, 2)
      t = cx(A(i, j), digits);
      s = [s ' ' repmat(' ', 1, width(j) - length(t) + (j > 1)) t];
    end
    s = [s ' ]'];
  end
end
```

```matlab
s = sqrt(0.5);
U = [s, 1i * s; 1i * s, s];
w = eig_sorted(U);
figure('Position', [100 100 600 600])
circle()
for k = 1:2, arrow([real(w(k)) imag(w(k))], '#2a78d6'), end
axis equal, xlim([-1.3 1.3]), ylim([-1.3 1.3]), grid on, title('eigenvalues')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$U$ is **unitary** when $U^\dagger U = I$. Then $\langle Uu, Uv\rangle = \langle u, v\rangle$, and each eigenvalue has $|\lambda| = 1$. Every unitary is $e^{iH}$ with $H$ Hermitian.

## Compute

```matlab
fprintf('U† U =\n%s\n', showmc(U' * U))
fprintf('eigenvalues %s\n', cx(w))
v = [3; 4i];
fprintf('|v| = %s, |U v| = %s\n', num(norm(v)), num(norm(U * v)))
```

```text
U† U =
[ 1  0 ]
[ 0  1 ]
eigenvalues [0.7071+0.7071i  0.7071-0.7071i]
|v| = 5, |U v| = 5
```

## Check

```matlab
H = [0, pi / 4; pi / 4, 0];
check(max(max(abs(expm(1i * H) - U))) < 1e-9, 'U = e^(iH)')
check(all(abs(abs(w) - 1) < 1e-9) && abs(norm(U * v) - 5) < 1e-9, 'lengths kept')
disp('unitary')
```

```text
unitary
```

### Answer

The unitary ones: $U^\dagger U = I$.

## Limits

Lengths are kept in the chosen inner product only.

## Exercises

1. Is a real orthogonal matrix unitary?
2. $|\det U|$?

### Solutions

1. Yes.
2. 1.

## Summary

- Unitary = length-preserving = exponential of $i$ times Hermitian.
