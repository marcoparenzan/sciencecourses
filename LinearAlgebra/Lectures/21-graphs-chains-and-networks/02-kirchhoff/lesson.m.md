# 21.2 Kirchhoff's laws are the four subspaces

**Question.** How do the currents divide in a network with a battery?

**You need:** 21.1, 16.5. **You get:** $A^\mathsf{T}CA$.

## The picture

```matlab
% Helpers of this lesson
function check(condition, what)
  if ~condition, error('check failed: %s', what); end
end

% A number with at most this many decimals.
function s = num(x, digits)
  if nargin < 2, digits = 4; end
  s = sprintf('%.*f', digits, x + 0);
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
edges = [1 2; 2 3; 1 3; 1 4; 4 3];
A = zeros(5, 4);
for e = 1:5, A(e, edges(e, 1)) = -1; A(e, edges(e, 2)) = 1; end
C = eye(5);                                  % unit conductances
K = A' * C * A;
inject = [1; 0; -1; 0];                      % 1 A in at node 1, out at node 3
free = [1 2 4];
v = K(free, free) \ [1; 0; 0];
potential = [v(1); v(2); 0; v(3)];
current = -(A * potential);
figure('Position', [100 100 700 400])
bar(1:5, current, 'FaceColor', '#2a78d6', 'EdgeColor', 'none')
xlabel('edge'), title('current in each wire')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

Potentials $x$, voltages $-Ax$, currents $y = -CAx$, and conservation $A^\mathsf{T}y = -f$:

$$A^\mathsf{T}CA\,x = f \tag{1}$$

Voltage law: voltages lie in $C(A)$. Current law: currents without sources lie in $N(A^\mathsf{T})$. One node must be grounded, because constants are in the null space.

## Compute

```matlab
fprintf('potentials %s\n', show(potential, 3))
fprintf('currents   %s\n', show(current, 3))
```

```text
potentials [0.5 0.25 0 0.25]
currents   [0.25 0.25 0.5 0.25 0.25]
```

## Check

```matlab
check(max(abs(A' * current + inject)) < 1e-9, 'current law')
check(abs(current(3) - 0.5) < 1e-9 && abs(current(1) - 0.25) < 1e-9, 'half direct, a quarter each side')
disp('conserved at every node')
```

```text
conserved at every node
```

### Answer

Half through the direct wire, a quarter through each two-wire path.

## Limits

Linear resistors only.

## Exercises

1. Is $A^\mathsf{T}CA$ invertible before grounding?
2. Total resistance between nodes 1 and 3?

### Solutions

1. No: constants.
2. $0.5\ \Omega$.

## Summary

- Networks are $A^\mathsf{T}CA$: symmetric and, once grounded, positive definite.
