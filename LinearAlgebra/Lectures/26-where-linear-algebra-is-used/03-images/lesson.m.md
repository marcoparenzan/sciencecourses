# 26.3 Images

**Question.** How are the edges of a picture found?

**You need:** 2.1, 17.6, 19.6.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Blur, sharpen, edges | convolution matrix | circulant maps (19.6) |
| Compression | pixel matrix | SVD and cosine transform (17.6, 19.8) |
| Removing motion blur | blur matrix | least squares, pseudoinverse (17.7) |
| Recognising faces | one column per picture | principal components (17.5) |

## The picture

```matlab
% Helpers of this lesson
function check(condition, what)
  if ~condition, error('check failed: %s', what); end
end
```

```matlab
n = 40;
P = zeros(n, n);
P(9:30, 11:32) = 1;
D = zeros(n, n);                       % difference of neighbours
for i = 1:n
  D(i, i) = -1;
  if i < n, D(i, i + 1) = 1; end
end
across = P * D';
down = D * P;
edges = sqrt(across .* across + down .* down);
figure('Position', [100 100 900 450])
subplot(1, 2, 1), imagesc([0.5 n - 0.5], [0.5 n - 0.5], flipud(P)), axis xy, colormap('viridis'), axis equal, title('picture P')
subplot(1, 2, 2), imagesc([0.5 n - 0.5], [0.5 n - 0.5], flipud(edges)), axis xy, colormap('viridis'), axis equal, title('edges')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

With $D$ the matrix of differences of neighbouring samples, differences down the columns are $DP$ and along the rows $PD^\mathsf{T}$. The edge strength is $\sqrt{(DP)^2 + (PD^\mathsf{T})^2}$, entry by entry. The first step is linear, the second is not.

## Compute

```matlab
fprintf('pixels: %d, pixels on an edge: %d\n', n * n, sum(sum(edges > 0.5)))
fprintf('rank of the picture: %d\n', rank(P))
```

```text
pixels: 1600, pixels on an edge: 87
rank of the picture: 1
```

## Check

```matlab
check(edges(19, 21) == 0 && edges(19, 10) > 0.5 && edges(8, 21) > 0.5, 'zero inside, large on the border')
check(rank(P) == 1, 'a rectangle has rank 1')
disp('edges found')
```

```text
edges found
```

### Answer

By differences of neighbouring pixels, which are matrix products; where the picture is flat they are zero.

## Limits

Differences amplify noise, so real detectors smooth first.
