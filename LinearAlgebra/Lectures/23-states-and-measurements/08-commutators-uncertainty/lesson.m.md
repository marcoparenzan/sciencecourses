# 23.8 Commutators and uncertainty

**Question.** Can a qubit have definite values of both $X$ and $Z$?

**You need:** 23.7, 14.9. **You get:** the uncertainty relation.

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

% A complex matrix, one row per line, with the columns aligned.
function s = showmc(A, digits)
  if nargin < 2, digits = 4; end
  width = zeros(1, size(A, 2));
  for i = 1:size(A, 1)
    for j = 1:size(A, 2), width(j) = max(width(j), length(cx(A(i, j), digits))); end
  end
  s = '';
  for i = 1:size(A, 1)
    if i > 1, s = [s sprintf('\n')]; end
    s = [s '['];
    for j = 1:size(A, 2)
      t = cx(A(i, j), digits);
      s = [s ' ' repmat(' ', 1, width(j) - length(t) + (j > 1)) t];
    end
    s = [s ' ]'];
  end
end
```

```matlab
function m = mean_of(A, v)
  m = real(v' * A * v);
end

function d = delta(A, v)
  d = sqrt(max(0, mean_of(A * A, v) - mean_of(A, v) ^ 2));
end

th = linspace(0, 360, 361);
dz = abs(sind(th));
dx = abs(cosd(th));
figure('Position', [100 100 800 450])
plot(th, dz, 'Color', '#2a78d6', 'LineWidth', 2, 'DisplayName', 'ΔZ'), hold on
plot(th, dx, 'Color', '#eb6834', 'LineWidth', 2, 'DisplayName', 'ΔX')
plot(th, dz .* dz + dx .* dx, '--', 'Color', '#000000', 'DisplayName', 'ΔZ² + ΔX²')
xlabel('θ, degrees'), ylim([0 1.4]), legend('Location', 'northeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

With $[A,B] = AB - BA$, for every state

$$\Delta A\,\Delta B \ge \tfrac12\,|\langle[A,B]\rangle| \tag{1}$$

It is Cauchy-Schwarz. Commuting observables share eigenvectors (14.9) and can both be definite. Here $[X, Z] = -2iY$.

## Compute

```matlab
X = [0 1; 1 0];
Y = [0, -1i; 1i, 0];
Z = [1 0; 0 -1];
C = X * Z - Z * X;
fprintf('XZ - ZX =\n%s\n', showmc(C))
```

```text
XZ - ZX =
[ 0  -2 ]
[ 2   0 ]
```

## Check

```matlab
check(max(max(abs(C - (-2i) * Y))) < 1e-12, '[X,Z] = -2iY')
rng(12)
for k = 1:500
  a = randn(); b = randn(); c = randn(); d = randn();
  v = [a + 1i * b; c + 1i * d];
  v = v / norm(v);
  check(delta(X, v) * delta(Z, v) >= abs(mean_of(Y, v)) - 1e-9, 'uncertainty')
end
disp('500 random states obey the bound')
```

```text
500 random states obey the bound
```

### Answer

No: $X$ and $Z$ do not commute and share no eigenvector.

## Limits

The bound can be zero for particular states while the two observables still cannot both be definite.

## Exercises

1. A state with $\Delta X = 0$?
2. Do $Z$ and $Z^2$ commute?

### Solutions

1. $|+\rangle$.
2. Yes.

## Summary

- Uncertainty is non-commutation.
