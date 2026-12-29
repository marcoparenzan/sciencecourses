# 23.4 Measuring in another basis

**Question.** $|+\rangle$ gives random results in the $0/1$ basis. In which basis is it certain?

**You need:** 23.3, 8.3. **You get:** that randomness depends on the question asked.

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
s = sqrt(0.5);
angle_of = linspace(0, 180, 181);
psi = [s; s];
figure('Position', [100 100 800 400])
plot(angle_of, (cosd(angle_of) * psi(1) + sind(angle_of) * psi(2)) .^ 2, 'Color', '#2a78d6', 'LineWidth', 2)
xlabel('angle of the first measurement axis, degrees'), ylabel('probability of the first outcome')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

For another orthonormal basis $|u_k\rangle$:

$$p_k = |\langle u_k|\psi\rangle|^2 \tag{1}$$

a change of basis $U^\dagger\psi$, then the Born rule.

## Compute

```matlab
U = [s s; s -s];
plus_state = [s; s];
coordinates = U' * plus_state;
fprintf('in the 0/1 basis:  %s\n', show(abs(plus_state) .^ 2, 2))
fprintf('in the +/- basis:  %s\n', show(abs(coordinates) .^ 2, 2))
```

```text
in the 0/1 basis:  [0.5 0.5]
in the +/- basis:  [1 0]
```

## Check

```matlab
check(abs(abs(coordinates(1)) - 1) < 1e-12 && abs(coordinates(2)) < 1e-12, 'certain')
disp('certain in the +/- basis')
```

```text
certain in the +/- basis
```

### Answer

In the basis $|+\rangle, |-\rangle$: there it gives $+$ every time.

## Limits

No basis makes *every* state certain, and no state is certain in all bases.

## Exercises

1. Measure $|0\rangle$ in the $\pm$ basis.
2. Then measure the result in $0/1$.

### Solutions

1. Half and half.
2. Half and half: the first measurement erased the information.

## Summary

- A measurement is a choice of orthonormal basis.
