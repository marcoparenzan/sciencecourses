# 26.15 Probability and random processes

**Question.** A sunny day is followed by a sunny one 9 times in 10, a rainy one by a sunny one 5 times in 10. In the long run, how many days are sunny?

**You need:** 13.1, 14.2, 14.4.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Weather, queues, board games | transition matrix | powers (14.2) |
| Long-run frequencies | transition matrix | eigenvector for 1 (13.1) |
| Chance of ever reaching a state | part of the transition matrix | solve (5.3) |
| Correlated random numbers | covariance matrix | Cholesky (16.6) |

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

% Eigenvalues (largest real part first) and unit eigenvectors, the largest component of each real and positive.
function [w, v] = eig_sorted(A)
  [V, D] = eig(A);
  w = diag(D);
  [~, order] = sortrows([-round(real(w) * 1e9) / 1e9, -imag(w)]);
  w = w(order); v = V(:, order);
  for j = 1:size(v, 2)
    magnitude = abs(v(:, j));
    k = find(magnitude >= max(magnitude) - 1e-9, 1);
    v(:, j) = v(:, j) * (conj(v(k, j)) / abs(v(k, j)));
  end
end
```

```matlab
P = [0.9 0.5; 0.1 0.5];
days = 0:10;
sunny = zeros(size(days)); rainy = zeros(size(days));
for k = days
  a = P ^ k * [1; 0]; b = P ^ k * [0; 1];
  sunny(k + 1) = a(1); rainy(k + 1) = b(1);
end
figure('Position', [100 100 700 450])
plot(days, sunny, 'o-', 'Color', '#2a78d6', 'DisplayName', 'starting sunny'), hold on
plot(days, rainy, 'o-', 'Color', '#eb6834', 'DisplayName', 'starting rainy')
xlabel('days later'), ylabel('probability of sun'), legend('Location', 'southeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$p_{k+1} = P p_k, \qquad P = \begin{bmatrix}0.9&0.5\\0.1&0.5\end{bmatrix} \tag{1}$$

Columns sum to 1, so 1 is an eigenvalue; the other is $0.4$, and its part dies out.

## Compute

```matlab
[w, V] = eig_sorted(P);
steady = real(V(:, 1));
steady = steady / sum(steady);
fprintf('eigenvalues %s, steady state %s\n', cx(w, 3), show(steady, 4))
```

```text
eigenvalues [1  0.4], steady state [0.8333 0.1667]
```

## Check

```matlab
check(abs(steady(1) - 5 / 6) < 1e-9, 'five sixths')
check(abs(real(w(2)) - 0.4) < 1e-9, '0.4')
disp('five days out of six')
```

```text
five days out of six
```

### Answer

Five out of six, whatever today is.

## Limits

A Markov chain remembers only the present; real weather has longer memory.
