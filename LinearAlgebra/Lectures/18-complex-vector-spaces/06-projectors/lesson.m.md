# 18.6 Projectors and the resolution of the identity

**Question.** What do the projectors of an orthonormal basis add up to?

**You need:** 18.1, 9.5. **You get:** the identity in pieces.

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
q1 = [0.8; 0.6]; q2 = [-0.6; 0.8]; v = [1; 1.5];
p1 = dot(q1, v) * q1;
p2 = dot(q2, v) * q2;
figure('Position', [100 100 600 600])
arrow(v, '#000000', 'v'), arrow(p1, '#2a78d6', 'P1 v'), arrow(p2, '#eb6834', 'P2 v')
plot([p1(1) v(1) p2(1)], [p1(2) v(2) p2(2)], '--', 'Color', '#8c8c8c')
axis equal, xlim([-1 2.2]), ylim([-0.5 2]), grid on, legend('Location', 'southeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

For an orthonormal basis $u_k$, $P_k = u_ku_k^\dagger$ satisfies

$$P_k^2 = P_k = P_k^\dagger, \quad P_jP_k = 0\ (j \ne k), \quad \sum_k P_k = I \tag{1}$$

and for normal $A$, $A = \sum_k \lambda_k P_k$.

## Compute

```matlab
s = sqrt(0.5);
a = [s; 1i * s];
b = [s; -1i * s];
Pa = a * a';
Pb = b * b';
fprintf('Pa =\n%s\nPb =\n%s\n', showmc(Pa), showmc(Pb))
fprintf('Pa + Pb =\n%s\n', showmc(Pa + Pb))
```

```text
Pa =
[  0.5  -0.5i ]
[ 0.5i    0.5 ]
Pb =
[   0.5  0.5i ]
[ -0.5i   0.5 ]
Pa + Pb =
[ 1  0 ]
[ 0  1 ]
```

## Check

```matlab
is_zero = @(M) max(max(abs(M))) < 1e-12;
check(is_zero(Pa + Pb - eye(2)), 'sum is I')
check(is_zero(Pa * Pb) && is_zero(Pa * Pa - Pa), 'projectors')
disp('resolution of the identity')
```

```text
resolution of the identity
```

### Answer

The identity.

## Limits

For a basis that is not orthonormal the outer products do not add to $I$.

## Exercises

1. $\operatorname{tr}P_k$?
2. Is $P_1 + P_2$ a projector?

### Solutions

1. 1.
2. Yes, because $P_1P_2 = 0$.

## Summary

- $\sum u_ku_k^\dagger = I$: split, act on each piece, add.
