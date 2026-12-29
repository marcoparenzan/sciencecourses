# 24.6 Rabi oscillations

**Question.** A two-level system is driven slightly off resonance. Can it be flipped completely?

**You need:** 24.3, 24.5. **You get:** how qubits are controlled.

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
```

```matlab
t = linspace(0, 4 * pi, 500);
figure('Position', [100 100 800 450])
colours = {'#2a78d6', '#eb6834', '#1b9e5a'};
for delta = 0:2
  w = sqrt(1 + delta * delta);
  plot(t, sin(w * t / 2) .^ 2 / (w * w), 'Color', colours{delta + 1}, 'LineWidth', 2, 'DisplayName', sprintf('detuning %d Ω', delta)), hold on
end
xlabel('Ω t'), ylabel('probability of flip'), ylim([0 1.3]), legend('Location', 'northeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

In the frame turning with the drive, $H = \tfrac12(\Delta Z + \Omega X)$, and from (24.3):

$$p_{0\to1}(t) = \frac{\Omega^2}{\Omega^2+\Delta^2}\sin^2\frac{\sqrt{\Omega^2+\Delta^2}\,t}{2} \tag{1}$$

## Compute

```matlab
function p = flip_probability(delta, s)
  X = [0 1; 1 0];
  Z = [1 0; 0 -1];
  psi = expm(-1i * s / 2 * (delta * Z + X)) * [1; 0];
  p = abs(psi(2)) ^ 2;
end

fprintf('on resonance at Ω t = pi: %s\n', num(flip_probability(0, pi)))
fprintf('detuned by Ω, best value: %s\n', num(flip_probability(1, pi / sqrt(2))))
```

```text
on resonance at Ω t = pi: 1
detuned by Ω, best value: 0.5
```

## Check

```matlab
check(abs(flip_probability(0, pi) - 1) < 1e-9 && abs(flip_probability(1, pi / sqrt(2)) - 0.5) < 1e-9, '1 and 1/2')
s = 0;
while s < 10
  check(flip_probability(1, s) <= 0.5 + 1e-9, 'never more than a half')
  s = s + 0.7;
end
disp('complete only on resonance')
```

```text
complete only on resonance
```

### Answer

No: the flip probability never exceeds $\Omega^2/(\Omega^2+\Delta^2)$.

## Limits

The rotating frame neglects a fast term: valid for weak drives near resonance.

## Exercises

1. A pulse of $\Omega t = \pi/2$ on $|0\rangle$, resonant?
2. Name of the $\Omega t = \pi$ pulse?

### Solutions

1. Equal superposition.
2. A $\pi$ pulse: a NOT gate up to phase.

## Summary

- Drive strength sets the speed; detuning limits the reach.
