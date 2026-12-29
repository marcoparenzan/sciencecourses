# 23.9 Spin and the Stern-Gerlach experiment

**Question.** Atoms leave a magnet "spin up", then pass a second magnet tilted by $\theta$. What fraction goes up again?

**You need:** 23.5, 23.6. **You get:** spin measurements along any direction.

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
th = linspace(0, 180, 181);
figure('Position', [100 100 800 450])
plot(th, cosd(th / 2) .^ 2, 'Color', '#2a78d6', 'LineWidth', 2, 'DisplayName', 'quantum: cos²(θ/2)'), hold on
plot(th, 1 - th / 180, '--', 'Color', '#8c8c8c', 'DisplayName', 'a naive straight line')
xlabel('tilt θ, degrees'), ylabel('fraction up'), legend('Location', 'northeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

The spin along the unit direction $n$ is $S_n = \tfrac\hbar2(n_xX + n_yY + n_zZ)$, with eigenvalues $\pm\hbar/2$. The up state along $n$ is the Bloch point $n$, so

$$p(\text{up}) = |\langle n|0\rangle|^2 = \cos^2\tfrac\theta2 = \frac{1 + \cos\theta}{2} \tag{1}$$

## Compute

```matlab
X = [0 1; 1 0];
Z = [1 0; 0 -1];
t = pi / 3;
Sn = sin(t) * X + cos(t) * Z;
[w, V] = eig_sorted(Sn);
w = real(w);
p = abs(V(:, 1)' * [1; 0]) ^ 2;
fprintf('eigenvalues (in units ħ/2) %s, fraction up %s\n', show(w, 2), num(p))
```

```text
eigenvalues (in units ħ/2) [1 -1], fraction up 0.75
```

## Check

```matlab
check(abs(p - 0.75) < 1e-9, 'cos^2 30')
check(abs(w(1) - 1) < 1e-9 && abs(w(2) + 1) < 1e-9, 'two spots')
disp('three quarters')
```

```text
three quarters
```

### Answer

$\cos^2(\theta/2)$: for $60^\circ$, three quarters.

## Limits

This is spin one half. Larger spins give more spots and larger matrices.

## Exercises

1. Second magnet at $90^\circ$?
2. Up along $z$, then $x$, then $z$ again: fraction up in the last?

### Solutions

1. Half.
2. Half: the $x$ measurement forgot $z$.

## Summary

- A magnet asks "up or down along this direction?" and only those two answers exist.
