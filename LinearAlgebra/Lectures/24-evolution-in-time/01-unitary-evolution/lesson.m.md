# 24.1 Evolution preserves length: unitary matrices

**Question.** Why must the change of a closed quantum system be a rotation?

**You need:** 18.4, 23.3. **You get:** the fourth rule.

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
```

```matlab
s = sqrt(0.5);
U = [cos(0.3), -sin(0.3); sin(0.3), cos(0.3)];
psi = [1; 0];
figure('Position', [100 100 600 600])
circle()
for k = 1:8
  arrow([real(psi(1)) real(psi(2))], '#2a78d6')
  psi = U * psi;
end
axis equal, xlim([-1.2 1.2]), ylim([-0.3 1.2]), grid on, title('eight steps, always on the circle')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

Probabilities must keep adding to 1, for every state, and evolution is linear:

$$|\psi'\rangle = U|\psi\rangle, \qquad U^\dagger U = I \tag{1}$$

**Rule 4.** A closed system evolves by a unitary matrix. It is reversible: $U^{-1} = U^\dagger$.

## Compute

```matlab
V = [s, 1i * s; 1i * s, s];
a = [0.6; 0.8];
b = [1i; 0];
fprintf('|V a| = %s\n', num(norm(V * a)))
fprintf('<a|b> = %s, <Va|Vb> = %s\n', cx(a' * b), cx((V * a)' * (V * b)))
```

```text
|V a| = 1
<a|b> = 0.6i, <Va|Vb> = 0.6i
```

## Check

```matlab
check(abs(norm(V * a) - 1) < 1e-12, 'length')
check(abs((V * a)' * (V * b) - a' * b) < 1e-12, 'angles')
disp('lengths and angles kept')
```

```text
lengths and angles kept
```

### Answer

Because probabilities must still add to 1, and linear maps that keep every length are unitary.

## Limits

Measurement is not unitary, and neither is a system that leaks into its surroundings.

## Exercises

1. Can two different states evolve into the same one?
2. Is a projector an allowed evolution?

### Solutions

1. No: $U$ is invertible.
2. No, unless it is $I$.

## Summary

- Closed systems rotate; nothing is lost.
