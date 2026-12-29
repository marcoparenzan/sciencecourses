# 15.13 Poles are eigenvalues

**Question.** A system has the transfer function $H(s) = \dfrac{s+2}{(s+1)(s+4)}$. Where are its poles inside a matrix?

**You need:** 13.3, 14.6, 15.12. **You get:** poles as eigenvalues, eigenvectors as the modes of the motion.

## The picture

On the left the plane of the complex numbers $s$: a cross for each pole, a circle for the zero. On the right what each pole does in time, and the first state of the system.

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
t = linspace(0, 4, 201);
figure('Position', [100 100 1000 400])
subplot(1, 2, 1)
plot([-1 -4], [0 0], 'x', 'Color', '#2a78d6', 'MarkerSize', 12, 'DisplayName', 'poles'), hold on
plot(-2, 0, 'o', 'Color', '#eb6834', 'MarkerSize', 9, 'DisplayName', 'zero')
xlim([-5 1]), ylim([-2 2]), grid on, legend('Location', 'northwest'), title('the s plane')
subplot(1, 2, 2)
plot(t, exp(-t), 'Color', '#2a78d6', 'LineWidth', 2, 'DisplayName', 'e^-t'), hold on
plot(t, exp(-4 * t), 'Color', '#eb6834', 'LineWidth', 2, 'DisplayName', 'e^-4t')
plot(t, (4 * exp(-t) - exp(-4 * t)) / 3, '--', 'Color', '#000000', 'DisplayName', 'x1(t)')
xlabel('time'), grid on, legend('Location', 'northeast'), title('the modes')
```

![Figure 1](lesson.m_images/cell-003-1.png)

The further left a pole is, the faster its mode dies.

## Equations

Write the system with a **state** $x$, an input $u$ and an output $y$:

$$\dot x = Ax + Bu, \qquad y = Cx + Du \tag{1}$$

With the Laplace transform and zero initial state, $sX = AX + BU$, so

$$H(s) = C(sI - A)^{-1}B + D \tag{2}$$

The inverse has $\det(sI - A)$ in the denominator: the characteristic polynomial (13.3). So a **pole** is an eigenvalue of $A$. Here

$$A = \begin{bmatrix}0&1\\-4&-5\end{bmatrix}, \quad B = \begin{bmatrix}0\\1\end{bmatrix}, \quad C = \begin{bmatrix}2&1\end{bmatrix}, \quad D = 0$$

With no input the motion is a sum of **modes** (15.6), one for each eigenvector:

$$x(t) = c_1 e^{\lambda_1 t} v_1 + c_2 e^{\lambda_2 t} v_2 \tag{3}$$

The eigenvalue says how fast a mode changes, the eigenvector says in which direction of the state it lives.

## Compute

```matlab
A = [0 1; -4 -5];
B = [0; 1]; C = [2 1];
v1 = [1; -1]; v2 = [1; -4]; x0 = [1; 0];
poles = sort(real(eig(A)), 'descend');
H1 = C * ((eye(2) - A) \ B);
% x0 = c1 v1 + c2 v2
c = [v1 v2] \ x0;
by_modes = c(1) * exp(-1) * v1 + c(2) * exp(-4) * v2;
by_expm = expm(A) * x0;
fprintf('poles = %s\n', show(poles', 4))
fprintf('H(1)  = %s\n', num(H1))
fprintf('x(1) from the modes: %s\n', show(by_modes', 4))
fprintf('x(1) from e^At:      %s\n', show(by_expm', 4))
```

```text
poles = [-1 -4]
H(1)  = 0.3
x(1) from the modes: [0.4844 -0.4661]
x(1) from e^At:      [0.4844 -0.4661]
```

## Check

```matlab
check(abs(H1 - 3 / 10) < 1e-12, 'H(1) = (1+2)/((1+1)(1+4))')
check(max(abs(by_modes - by_expm)) < 1e-12, 'modes and exponential agree')
disp('the poles are the eigenvalues of A')
```

```text
the poles are the eigenvalues of A
```

### Answer

They are the eigenvalues $-1$ and $-4$ of the state matrix $A$.

| Eigenvalue of $A$ | Motion |
|---|---|
| real, negative | dies out |
| real, positive | grows |
| complex, negative real part | damped oscillation |
| purely imaginary | steady oscillation, if it is not repeated in a Jordan block (14.6) |
| complex, positive real part | growing oscillation |

## Limits

Every pole is an eigenvalue, but an eigenvalue can be missing from $H$: a mode that the input does not reach or the output does not see (15.14). A repeated eigenvalue with too few eigenvectors also gives $t e^{\lambda t}$ (14.6).

## Exercises

1. Poles for $A = \begin{bmatrix}0&1\\-1&0\end{bmatrix}$?
2. Which mode of this lesson is left after a long time?

### Solutions

1. $\pm i$: a steady oscillation.
2. The slower one, $e^{-t}$, along $v_1$.

## Summary

- Poles are eigenvalues of $A$; eigenvectors are the shapes of the modes.
