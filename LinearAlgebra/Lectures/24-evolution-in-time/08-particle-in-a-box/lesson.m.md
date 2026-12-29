# 24.8 From a chain of sites to the particle in a box

**Question.** Which energies can a particle confined to a segment have?

**You need:** 24.4, 13.10. **You get:** quantisation from a matrix.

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
n = 120;
L = 1;
h = L / (n + 1);
x = (1:n) * h;
H = zeros(n, n);
for i = 1:n
  H(i, i) = 1 / (h * h);
  if i > 1, H(i, i - 1) = -0.5 / (h * h); H(i - 1, i) = -0.5 / (h * h); end
end
[V, D] = eig(H);
[E, order] = sort(diag(D));
V = V(:, order);
figure('Position', [100 100 800 450])
colours = {'#2a78d6', '#eb6834', '#1b9e5a'};
for k = 1:3
  plot(x, V(:, k) .^ 2 / h, 'Color', colours{k}, 'LineWidth', 2, 'DisplayName', sprintf('level %d', k)), hold on
end
xlabel('x'), ylabel('probability density'), legend('Location', 'northeast'), ylim([0 3])
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

With $\hbar = m = 1$, $H = -\tfrac12 d^2/dx^2$ on $[0, L]$ with $\psi = 0$ at the ends:

$$E_k = \frac{k^2\pi^2}{2L^2}, \qquad \psi_k = \sqrt{2/L}\,\sin\frac{k\pi x}{L} \tag{1}$$

The matrix is a chain of sites, each coupled to its neighbours.

## Compute

```matlab
levels = 1:4;
fprintf('matrix: %s\n', show(E(1:4), 2))
fprintf('exact:  %s\n', show(levels .^ 2 * pi * pi / 2, 2))
```

```text
matrix: [4.93 19.73 44.39 78.89]
exact:  [4.93 19.74 44.41 78.96]
```

## Check

```matlab
for k = 1:4
  check(abs(E(k) / (k * k * pi * pi / 2) - 1) < 0.002, 'k^2')
end
disp('discrete energies, growing as k^2')
```

```text
discrete energies, growing as k^2
```

### Answer

Only $E_k = k^2\pi^2/2L^2$, that is $\hbar^2k^2\pi^2/2mL^2$.

## Limits

The matrix has finitely many sites: only levels far below the highest are accurate.

## Exercises

1. Effect of doubling $L$?
2. Nodes of level $k$ inside the box?

### Solutions

1. Energies divided by 4.
2. $k - 1$.

## Summary

- Confinement selects the waves that fit.
