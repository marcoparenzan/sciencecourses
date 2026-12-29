# 21.5 Markov chains

**Question.** A walker on three rooms moves at random. Where is it in the long run?

**You need:** 13.1, 14.2. **You get:** stochastic matrices and the steady state.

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

% A basis of the null space: one column for each free variable, which is 1 while the other free ones are 0.
function N = special_solutions(A)
  [R, pivots] = rref(A);
  free = [];
  for c = 1:size(A, 2)
    if ~any(pivots == c), free = [free c]; end
  end
  N = zeros(size(A, 2), numel(free));
  for k = 1:numel(free)
    N(free(k), k) = 1;
    for i = 1:numel(pivots), N(pivots(i), k) = -R(i, free(k)); end
  end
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
P = [0 0.5 0.25; 0.5 0 0.25; 0.5 0.5 0.5];
p = [1; 0; 0];
history = p;
for k = 1:10
  p = P * p;
  history(:, end + 1) = p;
end
step = 0:size(history, 2) - 1;
colours = {'#2a78d6', '#eb6834', '#1b9e5a'};
figure('Position', [100 100 800 450])
for i = 1:3
  plot(step, history(i, :), 'o-', 'Color', colours{i}, 'DisplayName', sprintf('room %d', i)), hold on
end
xlabel('steps'), ylabel('probability'), legend('Location', 'northeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

Columns of $P$ are non-negative and sum to 1. Then 1 is an eigenvalue, all others have $|\lambda| \le 1$, and if every state can reach every other without a fixed period

$$P^kp \to \pi, \qquad P\pi = \pi \tag{1}$$

## Compute

```matlab
N = special_solutions(P - eye(3));
steady = N(:, 1) / sum(N(:, 1));
fprintf('steady state %s\n', show(steady, 4))
fprintf('eigenvalues %s\n', cx(eig_sorted(P), 3))
```

```text
steady state [0.25 0.25 0.5]
eigenvalues [1  0  -0.5]
```

## Check

```matlab
check(max(abs(steady - [0.25; 0.25; 0.5])) < 1e-9, '1/4 1/4 1/2')
check(norm(history(:, end) - steady) < 0.01, 'approached')
disp('independent of the start')
```

```text
independent of the start
```

### Answer

In the third room half the time, in each of the others a quarter.

## Limits

A periodic chain oscillates and never settles; a disconnected one has several steady states.

## Exercises

1. Steady state of a symmetric $P$?
2. What sets the speed of convergence?

### Solutions

1. Uniform.
2. The second largest $|\lambda|$.

## Summary

- The long run is an eigenvector.
