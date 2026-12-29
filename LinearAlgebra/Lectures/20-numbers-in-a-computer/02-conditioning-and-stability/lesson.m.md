# 20.2 Conditioning and stability

**Question.** An answer is wrong: is the problem to blame, or the method?

**You need:** 17.8, 20.1. **You get:** the two different culprits.

## The picture

Computing $1 - \cos x$ for small $x$: the problem is harmless, one formula is not.

```matlab
% Helpers of this lesson
function check(condition, what)
  if ~condition, error('check failed: %s', what); end
end
```

```matlab
x = logspace(-9, -1, 100);
bad = @(v) 1 - cos(v);
good = @(v) 2 * sin(v / 2) .^ 2;
figure('Position', [100 100 800 450])
loglog(x, abs(bad(x) - good(x)) ./ good(x) + 1e-17, 'Color', '#eb6834', 'LineWidth', 2, 'DisplayName', 'relative error of 1 - cos x')
xlabel('x'), legend('Location', 'northeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

**Conditioning** belongs to the problem: how much the exact answer moves when the data move ($\kappa$). **Stability** belongs to the algorithm: a stable one gives the exact answer to nearby data. Then

$$\text{error} \lesssim \kappa \times u \tag{1}$$

## Compute

```matlab
t = 1e-8;
fprintf('1 - cos(1e-8)      = %.6G\n', bad(t))
fprintf('2 sin^2(1e-8 / 2)  = %.6G\n', good(t))
```

```text
1 - cos(1e-8)      = 0
2 sin^2(1e-8 / 2)  = 5E-17
```

## Check

```matlab
check(bad(t) == 0 && abs(good(t) / 5e-17 - 1) < 1e-9, 'all digits lost against none')
disp('same mathematics, different arithmetic')
```

```text
same mathematics, different arithmetic
```

### Answer

Look at $\kappa$: if it is small and the result is bad, the method is unstable. Here subtracting two nearly equal numbers throws the digits away.

## Limits

No algorithm can rescue an ill-conditioned problem from uncertain data.

## Exercises

1. Which is ill-conditioned: a rotation or nearly parallel equations?
2. A stable way for $\sqrt{x+1} - \sqrt x$, large $x$?

### Solutions

1. The equations.
2. $1/(\sqrt{x+1} + \sqrt x)$.

## Summary

- Conditioning: the question. Stability: the method.
