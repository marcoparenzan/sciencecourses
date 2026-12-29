# 26.18 Tomography and medical imaging

**Question.** Can a picture be rebuilt from the sums along its lines?

**You need:** 9.3, 17.7.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Computed tomography | rays × pixels | least squares, projections (9.3) |
| Magnetic resonance | Fourier matrix | inverse FFT (19.5) |
| Removing blur and noise | ill-conditioned matrix | truncated SVD (17.8) |
| Separating signals in recordings | mixing matrix | SVD (17.3) |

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
truth = [0 1 0 1 3 1 0 1 2];                       % a 3 x 3 picture, row by row
[column, line_of] = meshgrid(0:2, 0:2);
i = reshape(line_of', 1, 9); j = reshape(column', 1, 9);
rays = [];
for a = 0:2
  rays(end + 1, :) = double(i == a);
  rays(end + 1, :) = double(j == a);
end
for d = -2:2, rays(end + 1, :) = double(i - j == d); end
for d = 0:4, rays(end + 1, :) = double(i + j == d); end
sums = rays * truth';
x = zeros(1, 9);
for sweep = 1:500
  for k = 1:size(rays, 1)
    r = rays(k, :);
    x = x + (sums(k) - dot(r, x)) / dot(r, r) * r;
  end
end
figure('Position', [100 100 900 450])
subplot(1, 2, 1), imagesc([0.5 2.5], [0.5 2.5], flipud(reshape(truth, 3, 3)')), axis xy, caxis([0 3]), colormap('viridis'), axis equal, title('object')
subplot(1, 2, 2), imagesc([0.5 2.5], [0.5 2.5], flipud(reshape(x, 3, 3)')), axis xy, caxis([0 3]), colormap('viridis'), axis equal, title('from 16 line sums')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

Each ray gives one equation $r_k^\mathsf{T}x = s_k$. **Kaczmarz's method** projects the current picture onto one of these hyperplanes after another:

$$x \leftarrow x + \frac{s_k - r_k^\mathsf{T}x}{|r_k|^2}\,r_k \tag{1}$$

## Compute

```matlab
fprintf('%d equations, %d unknowns, rank %d\n', size(rays, 1), numel(x), rank(rays))
fprintf('rebuilt %s\n', show(x, 3))
```

```text
16 equations, 9 unknowns, rank 9
rebuilt [0 1 0 1 3 1 0 1 2]
```

## Check

```matlab
check(norm(x - truth) < 1e-6, 'rebuilt')
disp('the picture is recovered')
```

```text
the picture is recovered
```

### Answer

Yes, when the rays give as many independent equations as there are pixels.

## Limits

Real scans have millions of pixels and noisy data: one stops early or penalises rough pictures.
