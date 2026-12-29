# 20.4 Why the normal equations lose digits

**Question.** Why not always fit data by solving $A^\mathsf{T}Ax = A^\mathsf{T}b$?

**You need:** 10.4, 17.8. **You get:** QR against normal equations.

## The picture

```matlab
% Helpers of this lesson
function check(condition, what)
  if ~condition, error('check failed: %s', what); end
end
```

```matlab
function A = vandermonde(n)
  t = linspace(0, 1, 30)';
  A = t .^ (0:n - 1);
end

function c = condition_of(M)
  s = svd(M);
  c = s(1) / s(end);
end

function text = short(v)
  text = regexprep(sprintf('%.1E', v), 'E([+]|(-))0*', 'E$1');
end

degrees = 2:10;
conditions = zeros(size(degrees));
for k = 1:numel(degrees), conditions(k) = condition_of(vandermonde(degrees(k))); end
figure('Position', [100 100 800 450])
semilogy(degrees, conditions, 'o-', 'Color', '#2a78d6', 'DisplayName', 'condition of A'), hold on
semilogy(degrees, conditions .^ 2, 'o-', 'Color', '#eb6834', 'DisplayName', 'condition of AᵀA')
xlabel('number of powers'), legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$\kappa(A^\mathsf{T}A) = \kappa(A)^2 \tag{1}$$

so about twice as many digits are lost. With $A = QR$ one solves $Rx = Q^\mathsf{T}b$, whose condition is $\kappa(A)$.

## Compute

```matlab
n = 9;
A = vandermonde(n);
truth = ones(n, 1);
b = A * truth;
normal = (A' * A) \ (A' * b);
q = zeros(30, n);
R = zeros(n, n);
for j = 1:n
  v = A(:, j);
  for i = 1:j - 1
    R(i, j) = dot(q(:, i), v);
    v = v - R(i, j) * q(:, i);
  end
  R(j, j) = norm(v);
  q(:, j) = v / R(j, j);
end
rest = b;
qtb = zeros(n, 1);
for i = 1:n                             % b is treated like one more column
  qtb(i) = dot(q(:, i), rest);
  rest = rest - qtb(i) * q(:, i);
end
via_qr = R \ qtb;
error_normal = max(abs(normal - truth));
error_qr = max(abs(via_qr - truth));
fprintf('error, normal equations: %s\n', short(error_normal))
fprintf('error, QR:               %s\n', short(error_qr))
```

```text
error, normal equations: 1.0E-5
error, QR:               1.2E-11
```

## Check

```matlab
check(error_qr < error_normal / 50, 'QR keeps many more digits')
disp('square the condition, lose the digits')
```

```text
square the condition, lose the digits
```

### Answer

Forming $A^\mathsf{T}A$ squares the condition number; QR or the SVD work on $A$ directly.

## Limits

For well-conditioned problems the normal equations are fine and cheaper.

## Exercises

1. $\kappa(A) = 10^8$: what is left of 16 digits with normal equations?
2. And with QR?

### Solutions

1. Essentially nothing.
2. About 8.

## Summary

- Never form $A^\mathsf{T}A$ when $A$ is nearly dependent.
