# 15.12 The transfer function is an eigenvalue

**Question.** Push a linear system with a sinusoid and, after a while, the same sinusoid comes out, only scaled and shifted. Why the same shape?

**You need:** 13.10, 15.6. **You get:** the transfer function $H(s)$ as the eigenvalue of the system on $e^{st}$.

## The picture

The system starts at rest and receives $u = \cos 2t$. After a short transient its output lies on a sinusoid of the same frequency, smaller and late.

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
```

```matlab
A = [0 1; -4 -5];
B = [0; 1]; C = [2 1];
% X = (sI - A)^-1 B, and H = C X
state = @(s, a, b) (s * eye(numel(b)) - a) \ b;
H = @(s, a, b, c) c * ((s * eye(numel(b)) - a) \ b);
t = linspace(0, 8, 401);
X = state(2i, A, B);
% from rest: x(t) = X e^st - e^At X
y = zeros(1, numel(t));
for k = 1:numel(t), y(k) = real(C * (X * exp(2i * t(k)) - expm(t(k) * A) * X)); end
steady = real(H(2i, A, B, C) * exp(2i * t));
figure('Position', [100 100 800 400])
plot(t, cos(2 * t), 'Color', '#8c8c8c', 'LineWidth', 1, 'DisplayName', 'input cos 2t'), hold on
plot(t, y, 'Color', '#2a78d6', 'LineWidth', 2, 'DisplayName', 'output from rest')
plot(t, steady, '--', 'Color', '#eb6834', 'DisplayName', 'H(2i) e^2it')
xlabel('time'), ylim([-1.2 1.8]), grid on, legend('Location', 'northeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

Take $\dot x = Ax + Bu$, $y = Cx$, and the input $u = e^{st}$. Look for a state with the same shape, $x = X e^{st}$. The derivative only multiplies by $s$:

$$sX = AX + B \quad\Longrightarrow\quad X = (sI - A)^{-1}B \tag{1}$$

$$y = C X e^{st} = H(s)\, e^{st}, \qquad H(s) = C(sI - A)^{-1}B \tag{2}$$

The system takes $e^{st}$ and returns a multiple of it: $e^{st}$ is an **eigenfunction** (13.10) and the **transfer function** $H(s)$ is its eigenvalue.

From another initial state there is a transient, a combination of the modes (15.6):

$$x(t) = X e^{st} + e^{At}\big(x(0) - X\big) \tag{3}$$

With $s = i\omega$ and a real system, $\cos\omega t$ comes out as $|H(i\omega)|\cos(\omega t + \arg H(i\omega))$: the **frequency response**.

Two consequences. Two systems in series multiply their $H$, in parallel they add them. And if the state is written in another basis, $x = Tz$, then

$$CT\,(sI - T^{-1}AT)^{-1}\,T^{-1}B = C(sI - A)^{-1}B \tag{4}$$

$H$ does not depend on the coordinates chosen for the state (8.3).

## Compute

```matlab
H1 = H(1, A, B, C);
Hw = H(2i, A, B, C);
% two copies in series: the output of the first is the input of the second
A2 = [0 1 0 0; -4 -5 0 0; 0 0 0 1; 2 1 -4 -5];
series = H(1, A2, [0; 1; 0; 0], [0 0 2 1]);
% another basis for the state
T = [1 1; 0 1];
Ti = inv(T);
other = H(1, Ti * A * T, Ti * B, C * T);
fprintf('H(1)  = %s\n', cx(H1))
fprintf('H(2i) = %s\n', cx(Hw))
fprintf('gain %s, phase %s degrees\n', num(abs(Hw)), num(angle(Hw) * 180 / pi))
fprintf('two in series: H(1) = %s\n', cx(series))
fprintf('in another basis: H(1) = %s\n', cx(other))
```

```text
H(1)  = 0.3
H(2i) = 0.2-0.2i
gain 0.2828, phase -45 degrees
two in series: H(1) = 0.09
in another basis: H(1) = 0.3
```

## Check

```matlab
check(abs(H1 - 3 / 10) < 1e-12, '(s+2)/((s+1)(s+4)) at s = 1')
check(abs(series - H1 * H1) < 1e-12, 'series multiply')
check(abs(other - H1) < 1e-12, 'no coordinates')
check(abs(y(end) - steady(end)) < 1e-3, 'the transient has gone')
disp('H(s) is the eigenvalue of the system on e^st')
```

```text
H(s) is the eigenvalue of the system on e^st
```

### Answer

Because $e^{st}$ is an eigenfunction of every linear system with constant coefficients. At $\omega = 2$ the output is $0.283$ times as large and $45°$ late.

## Limits

The steady output is reached only if the transient dies, that is if the eigenvalues of $A$ have negative real part. At a pole $sI - A$ has no inverse and (1) has no answer (15.13).

## Exercises

1. What comes out, after a while, for the constant input $u = 1$?
2. Two copies of the system in parallel: $H(1)$?

### Solutions

1. $H(0) = 2/4 = 0.5$.
2. $0.3 + 0.3 = 0.6$.

## Summary

- $e^{st}$ in, $H(s)e^{st}$ out: the transfer function is an eigenvalue.
