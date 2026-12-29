# 24.4 Energy eigenstates and phases

**Question.** Which states do not appear to change?

**You need:** 24.3, 14.1. **You get:** stationary states and beats.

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
function p = P0(H, start, s)
  psi = expm(-1i * s * H) * start;
  p = abs(psi(1)) ^ 2;
end

H = [2 1; 1 2];
[E, V] = eig_sorted(H);
E = real(E);
t = linspace(0, 8, 300);
first = zeros(size(t)); second = zeros(size(t));
for k = 1:numel(t)
  first(k) = P0(H, V(:, 1), t(k));
  second(k) = P0(H, [1; 0], t(k));
end
figure('Position', [100 100 800 450])
plot(t, first, 'Color', '#2a78d6', 'LineWidth', 2, 'DisplayName', 'start in an eigenstate'), hold on
plot(t, second, 'Color', '#eb6834', 'LineWidth', 2, 'DisplayName', 'start in |0>')
xlabel('t'), ylabel('probability of 0'), ylim([0 1.2]), legend('Location', 'southwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

If $H|E\rangle = E|E\rangle$ then $U(t)|E\rangle = e^{-iEt/\hbar}|E\rangle$: a global phase, **stationary**. In general

$$|\psi(t)\rangle = \sum_k c_k e^{-iE_kt/\hbar}|E_k\rangle \tag{1}$$

and only energy **differences** show: beats at $\omega = (E_1 - E_2)/\hbar$.

## Compute

```matlab
fprintf('energies %s\n', show(E, 2))
period = 2 * pi / (E(1) - E(2));
fprintf('beat period %s\n', num(period))
```

```text
energies [3 1]
beat period 3.1416
```

## Check

```matlab
check(abs(P0(H, V(:, 1), 3.3) - 0.5) < 1e-9, 'stationary')
check(abs(P0(H, [1; 0], period) - 1) < 1e-9 && P0(H, [1; 0], period / 2) < 1e-9, 'back after a period, gone after half')
disp('period pi')
```

```text
period pi
```

### Answer

The eigenstates of $H$: they only acquire a phase.

## Limits

With many incommensurate energies the state need not return in any short time.

## Exercises

1. Effect of adding $cI$ to $H$?
2. $\langle H\rangle$ over time?

### Solutions

1. A global phase: none observable.
2. Constant.

## Summary

- Energies give the frequencies; eigenstates stand still.
