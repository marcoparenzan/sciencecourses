# 26.7 Control systems

**Question.** Which feedback keeps an inverted pendulum upright?

**You need:** 15.6, 15.7, 14.8.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Model of the machine | state matrix A | linearisation |
| Is it stable? | A | eigenvalues (15.7) |
| Can it be steered? | [B AB A²B …] | rank (6.4) |
| Choose the behaviour | A − BK | eigenvalue placement |
| Estimate hidden states | observability matrix | rank and least squares (10.6) |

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
A = [0 1; 9.81 0];
B = [0; 1];
gain = [13.81 4];
Acl = A - B * gain;
t = linspace(0, 3, 150);
start = [0.1; 0];
free = zeros(size(t)); held = zeros(size(t));
for k = 1:numel(t)
  a = expm(t(k) * A) * start;
  b = expm(t(k) * Acl) * start;
  free(k) = min(a(1), 1.0); held(k) = b(1);
end
figure('Position', [100 100 800 450])
plot(t, free, 'Color', '#eb6834', 'LineWidth', 2, 'DisplayName', 'no control: falls'), hold on
plot(t, held, 'Color', '#2a78d6', 'LineWidth', 2, 'DisplayName', 'with feedback')
xlabel('seconds'), ylabel('angle, rad'), ylim([-0.05 0.6]), legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$x' = Ax + Bu, \qquad u = -Kx \;\Rightarrow\; x' = (A - BK)x \tag{1}$$

The pendulum has an eigenvalue $+\sqrt{9.81}$: unstable. With $K = (13.81, 4)$ both eigenvalues become $-2$.

## Compute

```matlab
open_loop = eig_sorted(A);
closed_loop = eig_sorted(Acl);
reach = [B, A * B];
fprintf('open loop   %s\n', cx(open_loop, 3))
fprintf('closed loop %s\n', cx(closed_loop, 3))
fprintf('rank of [B AB]: %d\n', rank(reach))
```

```text
open loop   [3.132  -3.132]
closed loop [-2  -2]
rank of [B AB]: 2
```

## Check

```matlab
check(real(open_loop(1)) > 3, 'unstable without control')
check(all(abs(real(closed_loop) + 2) < 1e-4), 'both at -2')
check(rank(reach) == 2, 'controllable')
disp('stabilised')
```

```text
stabilised
```

### Answer

$u = -(13.81\,\theta + 4\,\theta')$.

## Limits

The model is the linearisation near the upright position; motors have limits and sensors have noise.
