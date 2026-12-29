# 13.4 Reading eigenvalues from the picture

**Question.** Without computing: what are the eigenvalues of a projection, a mirror, a shear and a stretch?

**You need:** 13.1, 2.3. **You get:** eigenvalues from geometry.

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
names = {'stretch', 'shear', 'projection', 'mirror'};
matrices = {[2 0; 0 0.5], [1 1; 0 1], [0.5 0.5; 0.5 0.5], [0 1; 1 0]};
t = linspace(0, 2 * pi, 121);
ring = [cos(t); sin(t)];
figure('Position', [100 100 800 800])
for k = 1:4
  subplot(2, 2, k)
  M = matrices{k};
  image_of = M * ring;
  plot(ring(1, :), ring(2, :), 'Color', '#8c8c8c'), hold on
  plot(image_of(1, :), image_of(2, :), 'Color', '#2a78d6', 'LineWidth', 2)
  [w, v] = eig_sorted(M);
  arrow(real(w(1)) * real(v(:, 1)), '#eb6834'), arrow(real(w(2)) * real(v(:, 2)), '#1b9e5a')
  axis equal, xlim([-2.2 2.2]), ylim([-2.2 2.2]), title(names{k})
end
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

- Stretch $\mathrm{diag}(a,b)$: $a, b$, along the axes.
- Projection, $P^2 = P$: $\lambda^2 = \lambda$, so $\lambda \in \{1, 0\}$ (kept and flattened).
- Mirror, $H^2 = I$: $\lambda \in \{1, -1\}$ (in the mirror and across it).
- Shear: only $\lambda = 1$, with **one** direction.

## Compute

```matlab
for k = 1:4, fprintf('%-10s %s\n', names{k}, cx(eig_sorted(matrices{k}))), end
```

```text
stretch    [2  0.5]
shear      [1  1]
projection [1  0]
mirror     [1  -1]
```

## Check

```matlab
expected = [2 0.5; 1 1; 1 0; 1 -1];
for k = 1:4
  w = eig_sorted(matrices{k});
  check(max(abs(real(w) - expected(k, :)')) < 1e-7, names{k})
end
check(rank(matrices{2} - eye(2)) == 1, 'the shear keeps one direction only')
disp('all four read from the picture')
```

```text
all four read from the picture
```

### Answer

Projection: 1 and 0. Mirror: 1 and $-1$. Shear: 1 twice. Stretch: its two factors.

## Limits

The picture shows real directions only; a rotation shows none (13.5).

## Exercises

1. Eigenvalues of the projection onto a plane in space?
2. Of the mirror in that plane?

### Solutions

1. $1, 1, 0$.
2. $1, 1, -1$.

## Summary

- $P^2 = P$ forces 0 and 1; $H^2 = I$ forces $\pm1$.
