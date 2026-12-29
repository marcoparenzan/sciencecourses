# 15.7 Phase portraits: nodes, saddles, spirals, centres

**Question.** What kind of motion is $x' = \begin{bmatrix}-0.5&-2\\2&-0.5\end{bmatrix}x$?

**You need:** 15.6, 13.6. **You get:** the four kinds of equilibrium.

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
names = {'node', 'saddle', 'spiral', 'centre'};
matrices = {[-1 0; 0 -2], [1 0; 0 -1], [-0.5 -2; 2 -0.5], [0 -1; 1 0]};
angles = linspace(0, 2 * pi, 9);
figure('Position', [100 100 800 800])
for k = 1:4
  subplot(2, 2, k)
  step_matrix = expm(0.05 * matrices{k});
  for a = angles(1:8)
    x = [1.8 * cos(a + 0.1); 1.8 * sin(a + 0.1)];
    path_of = x;
    i = 0;
    while i < 80 && norm(x) < 4
      x = step_matrix * x;
      path_of = [path_of x];
      i = i + 1;
    end
    plot(path_of(1, :), path_of(2, :), 'Color', '#2a78d6', 'LineWidth', 1), hold on
  end
  axis equal, xlim([-2.5 2.5]), ylim([-2.5 2.5]), title(names{k})
end
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

The eigenvalues decide:

| Eigenvalues | Portrait |
|---|---|
| real, same sign | node |
| real, opposite signs | saddle |
| $a \pm bi$, $a \ne 0$ | spiral |
| $\pm bi$ | centre |

Stable exactly when every $\operatorname{Re}\lambda < 0$, since $|e^{\lambda t}| = e^{t\,\mathrm{Re}\lambda}$.

## Compute

```matlab
for k = 1:4, fprintf('%-7s %s\n', names{k}, cx(eig_sorted(matrices{k}))), end
```

```text
node    [-1  -2]
saddle  [1  -1]
spiral  [-0.5+2i  -0.5-2i]
centre  [i  -i]
```

## Check

```matlab
w = eig_sorted(matrices{3});
check(abs(real(w(1)) + 0.5) < 1e-9 && abs(imag(w(1)) - 2) < 1e-9, '-0.5 +/- 2i')
disp('inward spiral')
```

```text
inward spiral
```

### Answer

A stable spiral: it turns at rate 2 and shrinks as $e^{-t/2}$.

## Limits

Repeated and zero eigenvalues give borderline pictures not in the table.

## Exercises

1. Which of the four is unstable here?
2. In terms of the trace, when is a $2\times2$ system with positive determinant stable?

### Solutions

1. The saddle.
2. When the trace is negative.

## Summary

- Real part: grow or decay. Imaginary part: turn.
