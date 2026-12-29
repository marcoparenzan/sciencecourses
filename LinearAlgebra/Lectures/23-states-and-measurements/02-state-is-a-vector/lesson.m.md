# 23.2 A state is a unit vector

**Question.** Are $(1,0)$ and $(-1,0)$ different states? And $(1,1)/\sqrt2$ and $(1,-1)/\sqrt2$?

**You need:** 18.1. **You get:** the first rule of quantum mechanics.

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

function circle(radius, centre, color, width)
  if nargin < 1, radius = 1; end
  if nargin < 2, centre = [0 0]; end
  if nargin < 3, color = '#8c8c8c'; end
  if nargin < 4, width = 1; end
  t = linspace(0, 2 * pi, 241);
  plot(centre(1) + radius * cos(t), centre(2) + radius * sin(t), 'Color', color, 'LineWidth', width); hold on
end

% The point of the Bloch sphere of a qubit state (a vector) or of a density matrix.
function r = bloch(state)
  if isvector(state)
    state = state(:);
    rho = state * state' / real(state' * state);
  else
    rho = state;
  end
  r = [2 * real(rho(2, 1)), 2 * imag(rho(2, 1)), real(rho(1, 1) - rho(2, 2))];
end
```

```matlab
s = sqrt(0.5);
figure('Position', [100 100 600 600])
circle()
arrow([1 0], '#2a78d6', '|0>'), arrow([0 1], '#eb6834', '|1>'), arrow([s s], '#1b9e5a', '|+>'), arrow([s -s], '#000000', '|->')
axis equal, xlim([-1.4 1.6]), ylim([-1.4 1.4]), legend('Location', 'northeast'), title('states with real amplitudes')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

**Rule 1.** The state of a system is a unit vector $|\psi\rangle$ of a complex space:

$$|\psi\rangle = \alpha|0\rangle + \beta|1\rangle, \qquad |\alpha|^2 + |\beta|^2 = 1 \tag{1}$$

Vectors that differ only by a factor $e^{i\gamma}$ (a **global phase**) are the same state. A **relative** phase between $\alpha$ and $\beta$ matters.

A sum like (1) is called a **superposition** of $|0\rangle$ and $|1\rangle$: a linear combination (1.3). Lesson 23.11 shows why it is not the same as not knowing which of the two we have.

## Compute

```matlab
plus_state = [s; s];
minus_state = [s; -s];
turned = [1i * s; 1i * s];
fprintf('<+|->        = %s\n', cx(plus_state' * minus_state))
fprintf('|<+|i +>|^2  = %s\n', num(abs(plus_state' * turned) ^ 2, 3))
```

```text
<+|->        = 0
|<+|i +>|^2  = 1
```

## Check

```matlab
check(abs(plus_state' * minus_state) < 1e-12, 'orthogonal: completely different')
check(abs(abs(plus_state' * turned) - 1) < 1e-12, 'a phase changes nothing')
check(max(abs(bloch(plus_state) - bloch(turned))) < 1e-12, 'same point')
disp('global phase no, relative phase yes')
```

```text
global phase no, relative phase yes
```

### Answer

$(1,0)$ and $(-1,0)$ are the same state. $|+\rangle$ and $|-\rangle$ are not: they are orthogonal.

## Limits

This describes a system known as precisely as possible; partial knowledge needs 23.10.

## Exercises

1. Normalise $(1, 2i)$.
2. How many real numbers describe a qubit state?

### Solutions

1. $(1, 2i)/\sqrt5$.
2. Two: four, minus normalisation, minus phase.

## Summary

- State: unit vector up to a phase.
