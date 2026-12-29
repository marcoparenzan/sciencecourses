# 24.9 The harmonic oscillator and ladder operators

**Question.** What are the energy levels of a quantum spring?

**You need:** 24.4, 23.8. **You get:** equally spaced levels from matrix algebra.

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
```

```matlab
n = 12;
a = zeros(n, n);
for k = 1:n - 1, a(k, k + 1) = sqrt(k); end
number = a' * a;
figure('Position', [100 100 1000 450])
subplot(1, 2, 1), imagesc([0.5 n - 0.5], [0.5 n - 0.5], flipud(a)), axis xy, colormap('viridis'), axis equal, title('lowering operator a')
subplot(1, 2, 2)
for k = 0:5, plot([0 1], [k + 0.5, k + 0.5], 'Color', '#2a78d6', 'LineWidth', 2), hold on, end
xlim([-0.5 1.5]), ylim([0 6.5]), title('levels E/ħω')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

With $H = \hbar\omega(a^\dagger a + \tfrac12)$ and $[a, a^\dagger] = 1$:

$$a|n\rangle = \sqrt n\,|n-1\rangle, \qquad a^\dagger|n\rangle = \sqrt{n+1}\,|n+1\rangle, \qquad E_n = \hbar\omega(n + \tfrac12) \tag{1}$$

## Compute

```matlab
H = number + 0.5 * eye(n);
E = sort(eig(H));
fprintf('lowest levels %s\n', show(E(1:5), 2))
C = a * a' - a' * a;
fprintf('diagonal of [a, a+]: %s\n', show(diag(C), 2))
```

```text
lowest levels [0.5 1.5 2.5 3.5 4.5]
diagonal of [a, a+]: [1 1 1 1 1 1 1 1 1 1 1 -11]
```

## Check

```matlab
for k = 0:4, check(abs(E(k + 1) - (k + 0.5)) < 1e-9, 'n + 1/2'), end
for k = 1:n - 1, check(abs(C(k, k) - 1) < 1e-9, '[a, a+] = 1 except at the cut'), end
disp('equally spaced')
```

```text
equally spaced
```

### Answer

$\hbar\omega(n + \tfrac12)$: equally spaced, and never zero.

## Limits

The true matrices are infinite; the cut spoils the last diagonal entry, which is $-11$ here. No finite matrices can obey $[a,a^\dagger]=I$, since the trace of a commutator is zero.

## Exercises

1. $a|0\rangle$?
2. Spacing of the levels?

### Solutions

1. 0.
2. $\hbar\omega$.

## Summary

- Ladder operators climb equal steps.
