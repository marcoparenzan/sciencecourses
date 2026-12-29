# 19.8 Cosine transform and image compression

**Question.** How well is an $8\times8$ block described by a few of its cosine coefficients?

**You need:** 19.4, 17.6. **You get:** the idea inside picture compression.

## The picture

The 64 patterns of the basis, each a product of two sampled cosines.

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
```

```matlab
D = zeros(8, 8);
for k = 0:7
  if k == 0, weight = 1; else, weight = 2; end
  for j = 0:7
    D(k + 1, j + 1) = sqrt(weight / 8) * cos(pi * (j + 0.5) * k / 8);
  end
end
figure('Position', [100 100 700 700])
sheet = zeros(71, 71);
for u = 0:7
  for v = 0:7
    sheet(u * 9 + (1:8), v * 9 + (1:8)) = D(u + 1, :)' * D(v + 1, :);
  end
end
imagesc([0.5 70.5], [0.5 70.5], flipud(sheet)), axis xy, colormap('viridis'), hold on
for g = 1:7
  e = 9 * g - 1;
  fill([e, e + 1, e + 1, e], [0 0 71 71], '#ffffff')
  fill([0 71 71 0], [71 - e - 1, 71 - e - 1, 71 - e, 71 - e], '#ffffff')
end
axis equal, title('the 64 cosine patterns')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

With the orthogonal matrix $D$ of sampled cosines, a block $B$ has coefficients

$$C = DBD^\mathsf{T}, \qquad B = D^\mathsf{T}CD \tag{1}$$

Smooth blocks have their weight in the few low-frequency entries.

## Compute

```matlab
B = zeros(8, 8);
for i = 0:7
  for j = 0:7
    B(i + 1, j + 1) = 100 + 10 * i + 5 * j + 20 * (i > 4 && j > 4);
  end
end
C = D * B * D';
for keep = [1 2 4 8]
  fprintf('%2d coefficients: rms error %s\n', keep * keep, num(rms_error(D, B, C, keep), 3))
end

function e = rms_error(D, B, C, keep)
  K = zeros(8, 8);
  K(1:keep, 1:keep) = C(1:keep, 1:keep);
  back = D' * K * D;
  e = sqrt(sum(sum((back - B) .^ 2)) / 64);
end
```

```text
 1 coefficients: rms error 30.258
 4 coefficients: rms error 4.531
16 coefficients: rms error 2.943
64 coefficients: rms error 0
```

## Check

```matlab
check(max(max(abs(D * D' - eye(8)))) < 1e-12, 'orthogonal')
check(rms_error(D, B, C, 8) < 1e-9 && rms_error(D, B, C, 4) < rms_error(D, B, C, 2) && rms_error(D, B, C, 4) < 4, 'few coefficients are enough')
disp('most of the block in a few numbers')
```

```text
most of the block in a few numbers
```

### Answer

With 16 of the 64 coefficients the error is a few grey levels out of 255.

## Limits

Real formats also quantise the coefficients and code them compactly; sharp edges suffer most.

## Exercises

1. What is $C_{00}$?
2. Why cosines and not the DFT?

### Solutions

1. Eight times the mean of the block.
2. Cosines avoid the jump a periodic extension would create at the edges.

## Summary

- A good basis puts the information in few coordinates.
