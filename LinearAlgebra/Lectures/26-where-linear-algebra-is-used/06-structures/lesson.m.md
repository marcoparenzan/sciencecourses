# 26.6 Mechanics and structures

**Question.** How far do three masses hanging on a chain of springs sag?

**You need:** 16.5, 16.6.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Displacements under load | stiffness matrix | solve, Cholesky (16.6) |
| Natural frequencies, resonance | stiffness and mass matrices | eigenvalues (16.9) |
| Stresses and principal directions | stress tensor | spectral theorem (16.2) |
| Finite elements | large sparse symmetric matrix | iterative solvers |
| Will it collapse? | null space of the stiffness | null space (7.2) |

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
k = 100; g = 9.81;
K = [2 * k, -k, 0; -k, 2 * k, -k; 0, -k, k];
u = K \ [g; g; g];
figure('Position', [100 100 600 600])
for i = 1:3
  plot([0 1], [-i, -i - u(i)], '--', 'Color', '#8c8c8c'), hold on
  plot(0, -i, 'o', 'Color', '#8c8c8c', 'MarkerSize', 9)
  plot(1, -i - u(i), 'o', 'Color', '#2a78d6', 'MarkerSize', 9)
end
text(-0.1, -0.4, 'no load'), text(0.85, -0.4, 'loaded')
xlim([-0.5 1.5]), ylim([-4 0])
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

Force balance at each mass:

$$K u = f, \qquad K = k\begin{bmatrix}2&-1&0\\-1&2&-1\\0&-1&1\end{bmatrix} \tag{1}$$

## Compute

```matlab
values = sort(eig(K), 'descend');
fprintf('displacements %s m\n', show(u, 4))
fprintf('eigenvalues of K %s\n', show(values, 2))
```

```text
displacements [0.2943 0.4905 0.5886] m
eigenvalues of K [324.7 155.5 19.81]
```

## Check

```matlab
check(abs(u(1) - 3 * g / k) < 1e-9 && abs(u(2) - 5 * g / k) < 1e-9 && abs(u(3) - 6 * g / k) < 1e-9, '3, 5, 6 times g/k')
check(all(values > 0), 'stable: positive definite')
disp('the structure holds')
```

```text
the structure holds
```

### Answer

0.294, 0.491 and 0.589 m: the top spring carries three masses, the bottom one only one.

## Limits

Linear only while the springs stay within Hooke's law and displacements are small.
