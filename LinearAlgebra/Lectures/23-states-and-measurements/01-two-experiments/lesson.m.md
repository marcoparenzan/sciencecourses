# 23.1 Two experiments that ordinary probability does not explain

**Question.** Light passes a vertical polariser and is then blocked by a horizontal one. How can adding a third filter between them let light through?

**You need:** 9.5, 3.4. **You get:** why probabilities are not enough.

## The picture

A polariser projects onto its axis. Projections in different orders give different results.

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
```

```matlab
axis_of = @(degrees) [cosd(degrees); sind(degrees)];
P = @(degrees) axis_of(degrees) * axis_of(degrees)';
light = [cos(pi / 2); sin(pi / 2)];
two = P(0) * light;
mid = P(45) * light;
three = P(0) * mid;
figure('Position', [100 100 600 600])
arrow(light, '#000000', 'after the first filter'), arrow(mid, '#2a78d6', 'after the 45° filter'), arrow(three, '#eb6834', 'after the last')
axis equal, xlim([-0.2 1.2]), ylim([-0.2 1.2]), grid on, legend('Location', 'northeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

The light field is a vector; a polariser keeps the part along its axis $a$:

$$E \mapsto (a a^\mathsf{T})E, \qquad \text{intensity} = |E|^2 \tag{1}$$

The same holds one photon at a time: then $|E|^2$ is the **probability** that the photon passes. The second experiment, two slits, says the same thing: close one slit and some dark places light up.

## Compute

```matlab
fprintf('two filters:   intensity %s\n', num(two' * two, 3))
fprintf('three filters: intensity %s\n', num(three' * three, 3))
wave1 = 1; wave2 = -1;
fprintf('two slits at a dark point: |a+b|^2 = %s, |a|^2 + |b|^2 = %s\n', num(abs(wave1 + wave2) ^ 2), num(abs(wave1) ^ 2 + abs(wave2) ^ 2))
```

```text
two filters:   intensity 0
three filters: intensity 0.25
two slits at a dark point: |a+b|^2 = 0, |a|^2 + |b|^2 = 2
```

## Check

```matlab
check(two' * two < 1e-20 && abs(three' * three - 0.25) < 1e-12, '0 and a quarter')
check(max(max(abs(P(0) * P(45) - P(45) * P(0)))) > 0.1, 'order matters')
disp('amplitudes add before squaring')
```

```text
amplitudes add before squaring
```

### Answer

Each filter projects onto its own axis: from $90^\circ$ to $45^\circ$ to $0^\circ$ something survives at each step, a quarter in all.

## Limits

Classical waves explain the intensities. What they do not explain is that single photons, one by one, build up the same figures.

## Exercises

1. With the middle filter at $30^\circ$?
2. With many filters, turning a little each time?

### Solutions

1. $\cos^2 60^\circ\cos^2 30^\circ = 3/16$.
2. Almost all the light arrives, rotated.

## Summary

- Add amplitudes first, square after: that allows cancellation.
