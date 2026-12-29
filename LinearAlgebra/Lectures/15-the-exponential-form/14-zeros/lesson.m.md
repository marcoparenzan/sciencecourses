# 15.14 Zeros are eigenvalues too

**Question.** Can a system move, pushed by an input, while its output stays exactly zero?

**You need:** 15.13, 7.6. **You get:** zeros as the places where a block matrix loses rank, and poles that cancel.

## The picture

The system of 15.13, the input $u = -2e^{-2t}$ and the initial state $(1, -2)$. The state and the input move; the output does not. Here $x_2$ (thick) and $u$ (dotted) are the same curve.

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
t = linspace(0, 3, 151);
M = [0 1 0; -4 -5 1; 0 0 -2];
z0 = [1; -2; -2]; C = [2 1];
path_of = zeros(3, numel(t));
for k = 1:numel(t), path_of(:, k) = expm(t(k) * M) * z0; end
figure('Position', [100 100 800 400])
plot(t, path_of(1, :), 'Color', '#2a78d6', 'LineWidth', 2, 'DisplayName', 'x1'), hold on
plot(t, path_of(2, :), 'Color', '#eb6834', 'LineWidth', 5, 'DisplayName', 'x2')
plot(t, path_of(3, :), ':', 'Color', '#1b9e5a', 'LineWidth', 2, 'DisplayName', 'u')
plot(t, C * path_of(1:2, :), '--', 'Color', '#000000', 'DisplayName', 'y')
xlabel('time'), grid on, legend('Location', 'southeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

A **zero** is an $s_0$ for which an input $u e^{s_0 t}$ and a state $x e^{s_0 t}$, not both zero, give $y = 0$. Put them in $\dot x = Ax + Bu$, $y = Cx + Du$:

$$R(s_0)\begin{bmatrix}x\\u\end{bmatrix} = 0, \qquad R(s) = \begin{bmatrix}sI - A & -B\\ C & D\end{bmatrix} \tag{1}$$

$R(s)$ is **Rosenbrock's system matrix**: a zero is where it loses rank, so it has a null space (7.6). Written $Mv = sNv$, with $M = \begin{bmatrix}A&B\\C&D\end{bmatrix}$ and $N = \begin{bmatrix}I&0\\0&0\end{bmatrix}$, it is an eigenvalue problem with a second matrix on the right.

With one input and one output and $D \neq 0$, solve $0 = Cx + Du$ for $u$: the zeros are the eigenvalues of

$$A - B D^{-1} C \tag{2}$$

## Compute

```matlab
A = [0 1; -4 -5];
B = [0; 1];
R = @(s) [s -1 0; 4 s+5 -1; 2 1 0];
y = max(abs(C * path_of(1:2, :)));
words = {'False', 'True'};
fprintf('det R(0)  = %s\n', num(det(R(0))))
fprintf('det R(-2) = %s\n', num(abs(det(R(-2)))))
fprintf('output stays at zero: %s\n', words{(y < 1e-12) + 1})
% the same system with D = 1
with_d = sort(real(eig([0 1; -6 -6])), 'descend');
fprintf('zeros with D = 1: %s\n', show(with_d', 4))
% another output, C = [1 1]: one pole disappears
other = [1 1] * ((eye(2) - A) \ B);
fprintf('C = [1 1]: C v1 = %s, H(1) = %s\n', num([1 1] * [1; -1]), num(other))
```

```text
det R(0)  = 2
det R(-2) = 0
output stays at zero: True
zeros with D = 1: [-1.2679 -4.7321]
C = [1 1]: C v1 = 0, H(1) = 0.2
```

## Check

```matlab
check(abs(det(R(-2))) < 1e-12 && y < 1e-12, 's = -2 is a zero')
check(max(abs(with_d .^ 2 + 6 * with_d + 6)) < 1e-10, 'zeros of s^2 + 6s + 6')
check(abs(other - 1 / 5) < 1e-12, 'H(s) = 1/(s+4)')
disp('zeros are where the block matrix loses rank')
```

```text
zeros are where the block matrix loses rank
```

### Answer

Yes: at a zero. Here $s_0 = -2$, with the input and the state in the null space of $R(-2)$.

With $C = \begin{bmatrix}1&1\end{bmatrix}$ the zero sits at $-1$, on a pole. The eigenvector $v_1 = (1,-1)$ has $Cv_1 = 0$: the output cannot see that mode, and $H(s) = 1/(s+4)$ has one pole although $A$ has two eigenvalues.

## Limits

Poles depend only on $A$; zeros depend on $A$, $B$, $C$ and $D$. The poles of $H$ are all the eigenvalues of $A$ only when every mode is reached by the input and seen by the output (a **minimal** system).

## Exercises

1. Which $u$ and $x$ go with the zero if the input is twice as large?
2. Zeros when $D = 0$, $C = \begin{bmatrix}1&0\end{bmatrix}$?

### Solutions

1. Twice the state: the null space is a line.
2. None: $\det R(s) = 1$ for every $s$.

## Summary

- Zeros are where $R(s)$ loses rank: an input that the output does not show.
