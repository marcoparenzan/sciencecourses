# 24.2 The Schrödinger equation for two levels

**Question.** A system has two states of the same energy, coupled with strength $\Omega$. It starts in the first: where is it at time $t$?

**You need:** 24.1, 15.6. **You get:** the equation of motion.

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
```

```matlab
t = linspace(0, 2 * pi, 300);
figure('Position', [100 100 800 450])
plot(t, cos(t) .^ 2, 'Color', '#2a78d6', 'LineWidth', 2, 'DisplayName', 'in state 0'), hold on
plot(t, sin(t) .^ 2, 'Color', '#eb6834', 'LineWidth', 2, 'DisplayName', 'in state 1')
xlabel('Ω t'), ylabel('probability'), legend('Location', 'northeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$i\hbar\,\frac{d}{dt}|\psi\rangle = H|\psi\rangle \tag{1}$$

$H$ is Hermitian, the energy. With $\hbar = 1$ and $H = \Omega X$: $\psi(t) = (\cos\Omega t, -i\sin\Omega t)$.

## Compute

```matlab
H = [0 1; 1 0];
time = 1;
start = [1; 0];
psi = expm(-1i * time * H) * start;
fprintf('psi(1) = %s\n', cx(psi))
fprintf('probabilities %s\n', show(abs(psi) .^ 2, 4))
```

```text
psi(1) = [0.5403  -0.8415i]
probabilities [0.2919 0.7081]
```

## Check

```matlab
check(abs(psi(1) - cos(1)) < 1e-12 && abs(psi(2) + 1i * sin(1)) < 1e-12, 'cos, -i sin')
h = 1e-5;
later = expm(-1i * (time + h) * H) * start;
rate = 1i * (later - psi) / h;
check(max(abs(rate - H * psi)) < 1e-4, 'equation (1)')
disp('oscillation between the two states')
```

```text
oscillation between the two states
```

### Answer

In the first with probability $\cos^2\Omega t$, in the second with $\sin^2\Omega t$.

## Limits

$H$ is taken constant; a time-dependent $H$ needs a product of many short steps.

## Exercises

1. When is the transfer complete?
2. Why is the factor $i$ essential?

### Solutions

1. At $t = \pi/2\Omega$.
2. It makes $-iH$ anti-Hermitian, so evolution is unitary.

## Summary

- Schrödinger: $i\hbar\,\dot\psi = H\psi$, a linear system like 15.6.
