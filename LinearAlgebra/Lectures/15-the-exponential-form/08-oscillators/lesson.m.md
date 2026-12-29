# 15.8 Oscillators and coupled oscillators

**Question.** Two equal masses on three equal springs: at which frequencies can they swing in step?

**You need:** 15.6, 13.1. **You get:** normal modes.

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
[values, modes] = eig_sorted(K);
values = real(values); modes = real(modes);
t = linspace(0, 20, 400);
w1 = sqrt(values(2)); w2 = sqrt(values(1));
first = 0.5 * (cos(w1 * t) + cos(w2 * t));
second = 0.5 * (cos(w1 * t) - cos(w2 * t));
figure('Position', [100 100 900 450])
plot(t, first, 'Color', '#2a78d6', 'DisplayName', 'mass 1'), hold on
plot(t, second, 'Color', '#eb6834', 'DisplayName', 'mass 2')
xlabel('t'), legend('Location', 'southeast'), title('push mass 1: the energy travels')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

With unit masses and springs:

$$x'' = -Kx, \qquad K = \begin{bmatrix}2&-1\\-1&2\end{bmatrix} \tag{1}$$

Try $x = v\cos\omega t$: then $Kv = \omega^2 v$. Frequencies are square roots of eigenvalues, shapes are eigenvectors.

## Compute

```matlab
fprintf('omega = %s and %s\n', num(w1), num(w2))
fprintf('modes (columns):\n%s\n', showm(modes))
```

```text
omega = 1 and 1.7321
modes (columns):
[  0.7071  0.7071 ]
[ -0.7071  0.7071 ]
```

## Check

```matlab
check(abs(w1 - 1) < 1e-9 && abs(w2 - sqrt(3)) < 1e-9, '1 and sqrt 3')
[s, y] = ode45(@(s, y) [y(3); y(4); -2 * y(1) + y(2); y(1) - 2 * y(2)], [0 10], [1; 0; 0; 0], odeset('RelTol', 1e-9, 'AbsTol', 1e-12));
check(abs(y(end, 1) - 0.5 * (cos(10 * w1) + cos(10 * w2))) < 1e-3, 'two modes added')
disp('two normal modes')
```

```text
two normal modes
```

### Answer

At $\omega = 1$ (together) and $\omega = \sqrt3$ (opposite).

## Limits

Real oscillators are damped and, for large swings, not linear.

## Exercises

1. Which mode does not stretch the middle spring?
2. How many modes for ten masses?

### Solutions

1. The one where both move together.
2. Ten.

## Summary

- A coupled system is independent oscillators seen in another basis.
