# 26.16 Biology and populations

**Question.** Young, adult and old animals reproduce and survive at given rates. Does the population grow?

**You need:** 13.2, 13.8, 14.4.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Age-structured populations | Leslie matrix | dominant eigenvalue (13.8) |
| Spread of an epidemic at its start | next-generation matrix | spectral radius (14.4) |
| Networks of genes and metabolism | stoichiometric matrix | null space (7.2) |
| Comparing many measurements | samples × genes | principal components (17.5) |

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
L = [0 1.5 1; 0.6 0 0; 0 0.8 0];
x = [100; 0; 0];
for k = 1:20
  x(:, end + 1) = L * x(:, end);
end
year = 0:size(x, 2) - 1;
colours = {'#2a78d6', '#eb6834', '#1b9e5a'};
names = {'young', 'adult', 'old'};
figure('Position', [100 100 800 450])
for i = 1:3
  plot(year, x(i, :), 'Color', colours{i}, 'DisplayName', names{i}), hold on
end
xlabel('years'), legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$x_{k+1} = L x_k, \qquad L = \begin{bmatrix}0&1.5&1\\0.6&0&0\\0&0.8&0\end{bmatrix} \tag{1}$$

The first row holds births, the lower diagonal survival. The largest eigenvalue is the growth factor; its eigenvector the stable age mix.

## Compute

```matlab
[w, V] = eig_sorted(L);
mix = real(V(:, 1));
mix = mix / sum(mix);
fprintf('growth factor %s\n', num(real(w(1))))
fprintf('stable mix %s\n', show(mix, 3))
```

```text
growth factor 1.1481
stable mix [0.53 0.277 0.193]
```

## Check

```matlab
check(real(w(1)) > 1.14 && real(w(1)) < 1.16 && abs(imag(w(1))) < 1e-9, 'about 1.15')
last = x(:, end) ./ x(:, end - 1);
check(max(abs(last - real(w(1)))) < 0.01, 'the simulation settles to that factor')
disp('growing')
```

```text
growing
```

### Answer

Yes, by about 15 % a year once the age mix has settled.

## Limits

Constant rates: no limit of food or space.
