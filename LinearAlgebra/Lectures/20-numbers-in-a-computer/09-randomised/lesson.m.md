# 20.9 Randomised methods

**Question.** Can random vectors find the main directions of a large matrix?

**You need:** 17.5, 6.4. **You get:** the randomised SVD.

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
rng(14)
m = 120; n = 80; r = 5;
L = randn(r, m)';
W = randn(n, r)';
A = L * W + 0.01 * randn(n, m)';
exact = svd(A);
Omega = randn(r + 5, n)';
Q = orth(A * Omega);
approx = svd(Q' * A);
figure('Position', [100 100 800 450])
semilogy(1:15, exact(1:15), 'o-', 'Color', '#2a78d6', 'DisplayName', 'exact'), hold on
semilogy(1:numel(approx), approx, 'x', 'Color', '#eb6834', 'MarkerSize', 10, 'DisplayName', 'from 10 random vectors')
xlabel('index'), ylabel('singular value'), legend('Location', 'northeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$Y = A\Omega$ with random $\Omega$ of $k + p$ columns spans, with high probability, nearly the dominant column space. Then $Q = \mathrm{orth}(Y)$ and

$$A \approx Q\,(Q^\mathsf{T}A) \tag{1}$$

an SVD of a matrix with only $k + p$ rows.

## Compute

```matlab
fprintf('exact      %s\n', show(exact(1:5), 3))
fprintf('randomised %s\n', show(approx(1:5), 3))
```

```text
exact      [107.162 95.854 84.604 83.516 65.178]
randomised [107.161 95.854 84.604 83.515 65.178]
```

## Check

```matlab
check(max(abs(exact(1:5) - approx(1:5)) ./ exact(1:5)) < 1e-3, 'the five large values')
disp('good directions from random probes')
```

```text
good directions from random probes
```

### Answer

Yes: a few more probes than the rank capture the large singular values almost exactly.

## Limits

It works when the singular values fall quickly; a flat spectrum gives poor approximations.

## Exercises

1. Why $p$ extra columns?
2. Cost compared with a full SVD?

### Solutions

1. To make missing a direction very unlikely.
2. Proportional to $mn(k+p)$ instead of $mn\min(m,n)$.

## Summary

- Randomness is a cheap way to sample a column space.
