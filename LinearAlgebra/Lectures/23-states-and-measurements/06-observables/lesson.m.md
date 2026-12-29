# 23.6 Observables are Hermitian matrices

**Question.** Which values can the quantity $\begin{bmatrix}2&1\\1&2\end{bmatrix}$ show, and with what probabilities for $|0\rangle$?

**You need:** 18.3, 16.2. **You get:** the third rule.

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

% An arrow in the plane from start to start + v.
function arrow(v, color, label, start, width)
  if nargin < 3, label = ''; end
  if nargin < 4, start = [0 0]; end
  if nargin < 5, width = 2; end
  quiver(start(1), start(2), v(1), v(2), 0, 'Color', color, 'LineWidth', width, 'DisplayName', label);
  hold on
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
```

```matlab
A = [2 1; 1 2];
[w, Q] = eig_sorted(A);
w = real(w); Q = real(Q);
figure('Position', [100 100 600 600])
arrow([1 0], '#000000', 'state |0>')
arrow(Q(:, 1), '#2a78d6', 'eigenvector, value 3'), arrow(Q(:, 2), '#eb6834', 'eigenvector, value 1')
circle(), axis equal, xlim([-1.3 1.5]), ylim([-1.3 1.3]), legend('Location', 'southwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

**Rule 3.** A measurable quantity is a Hermitian matrix $A = \sum_k a_k P_k$. A measurement returns one eigenvalue $a_k$, with probability

$$p_k = \langle\psi|P_k|\psi\rangle \tag{1}$$

and leaves the state in that eigenspace. Hermitian is what makes the values real and the outcomes orthogonal.

## Compute

```matlab
psi = [1; 0];
[values, V] = eig_sorted(A);
values = real(values);
p = [abs(V(:, 1)' * psi) ^ 2, abs(V(:, 2)' * psi) ^ 2];
fprintf('values %s, probabilities %s\n', show(values, 2), show(p, 2))
```

```text
values [3 1], probabilities [0.5 0.5]
```

## Check

```matlab
check(abs(values(1) - 3) < 1e-9 && abs(values(2) - 1) < 1e-9, '3 and 1')
check(abs(p(1) - 0.5) < 1e-9 && abs(p(1) + p(2) - 1) < 1e-9, 'half each')
disp('3 or 1')
```

```text
3 or 1
```

### Answer

3 or 1, each with probability $\tfrac12$.

## Limits

The matrix entries themselves are never measured; only eigenvalues come out.

## Exercises

1. Values of $Z$?
2. Outcome of measuring $I$?

### Solutions

1. $\pm1$.
2. Always 1; nothing is learnt and nothing changes.

## Summary

- Observable: Hermitian. Results: eigenvalues. Aftermath: eigenvector.
