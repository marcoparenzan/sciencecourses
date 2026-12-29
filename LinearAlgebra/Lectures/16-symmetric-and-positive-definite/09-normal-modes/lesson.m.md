# 16.9 Small vibrations and normal modes

**Question.** A heavy and a light mass on three springs: what are the frequencies?

**You need:** 15.8, 16.5. **You get:** the generalised problem $Kv = \omega^2 Mv$.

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
K = [2 -1; -1 2];
m = [4 1];
half = diag([1 / sqrt(m(1)), 1 / sqrt(m(2))]);
[values, y] = eig_sorted(half * K * half);
values = real(values); y = real(y);
v = half * y;
figure('Position', [100 100 800 400])
for k = 1:2
  subplot(1, 2, k)
  shape = v(:, k) / max(abs(v(:, k)));
  if k == 1, colour = '#eb6834'; else, colour = '#2a78d6'; end
  bar([1 2], shape, 'FaceColor', colour)
  ylim([-1.1 1.1]), title(sprintf('ω = %s', num(sqrt(values(k)), 3)))
end
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$M x'' = -Kx \;\Rightarrow\; Kv = \omega^2 M v \tag{1}$$

With $y = M^{1/2}v$ it becomes an ordinary symmetric problem $M^{-1/2}KM^{-1/2}y = \omega^2 y$. The modes are orthogonal **in the inner product of the masses**: $v_1^\mathsf{T}Mv_2 = 0$.

## Compute

```matlab
fprintf('omega^2 = %s\n', show(values, 4))
fprintf('shapes (columns):\n%s\n', showm(v))
M = [4 0; 0 1];
fprintf('v1^T M v2 = %s\n', num(v(:, 1)' * M * v(:, 2), 10))
```

```text
omega^2 = [2.1514 0.3486]
shapes (columns):
[ -0.1449  0.4785 ]
[  0.9571  0.2898 ]
v1^T M v2 = 0
```

## Check

```matlab
for k = 1:2
  check(norm(K * v(:, k) - values(k) * (M * v(:, k))) < 1e-9, 'K v = w^2 M v')
end
check(abs(v(:, 1)' * M * v(:, 2)) < 1e-9, 'M-orthogonal')
disp('two modes')
```

```text
two modes
```

### Answer

$\omega^2 = (5 \pm \sqrt{13})/4$, so $\omega \approx 1.467$ (opposite) and $0.591$ (together).

## Limits

Small swings only; real springs stiffen and damping couples the modes.

## Exercises

1. Which mode moves mainly the light mass?
2. Both masses 1: the frequencies?

### Solutions

1. The fast one.
2. 1 and $\sqrt3$.

## Summary

- Mass and stiffness, both symmetric, give real frequencies and independent modes.
