# 22.8 A neural network layer: a linear map and a bend

**Question.** Can a matrix separate the points of "exclusive or"?

**You need:** 3.1, 12.8. **You get:** why layers need a non-linearity.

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
inputs = [0 0; 0 1; 1 0; 1 1];
target = [0; 1; 1; 0];
W = [1 1; 1 1];
bias = [0 -1];
hidden = max(0, inputs * W' + bias);
figure('Position', [100 100 1000 450])
colours = {'#2a78d6', '#eb6834'};
subplot(1, 2, 1)
for i = 1:4, plot(inputs(i, 1), inputs(i, 2), 'o', 'Color', colours{target(i) + 1}, 'MarkerSize', 14), hold on, end
xlim([-0.5 1.5]), ylim([-0.5 1.5]), title('inputs: not separable by a line')
subplot(1, 2, 2)
for i = 1:4, plot(hidden(i, 1), hidden(i, 2), 'o', 'Color', colours{target(i) + 1}, 'MarkerSize', 14), hold on, end
plot([0 2.5], [-0.25 1], '--', 'Color', '#8c8c8c')
xlim([-0.5 2.5]), ylim([-0.5 1.5]), title('after the layer: separable')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$h = \sigma(Wx + b), \qquad y = c^\mathsf{T}h \tag{1}$$

Without $\sigma$, two layers are one matrix: $W_2(W_1x) = (W_2W_1)x$. The bend folds the plane so that a later line can separate.

## Compute

```matlab
c = [1; -2];
output = hidden * c;
fprintf('outputs %s\n', show(output, 0))
A = [0 0 1; 0 1 1; 1 0 1; 1 1 1];
best = (A' * A) \ (A' * target);
fprintf('best purely linear fit: %s\n', show(A * best, 2))
```

```text
outputs [0 1 1 0]
best purely linear fit: [0.5 0.5 0.5 0.5]
```

## Check

```matlab
check(isequal(output, target), 'exclusive or computed')
check(max(abs(A * best - 0.5)) < 1e-9, 'a linear map can only say one half')
disp('one bend is enough here')
```

```text
one bend is enough here
```

### Answer

No: the best linear map answers 0.5 everywhere. With one layer and a bend, yes.

## Limits

Here the weights were chosen by hand; training finds them by gradient descent (22.7), with no guarantee of the best.

## Exercises

1. Two linear layers without $\sigma$: what are they?
2. Shape of $W$ from 784 inputs to 10 outputs?

### Solutions

1. One linear layer.
2. $10\times784$.

## Summary

- Networks are matrices with bends between them.
