# 26.4 Computer graphics and games

**Question.** How does one matrix turn a shape about a point that is not the origin?

**You need:** 2.3, 3.1, 8.6.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Move, turn, scale a shape | homogeneous matrices | composition (3.1) |
| Camera and perspective | 4×4 projection matrix | division by the last coordinate |
| 3D orientation of objects | rotation matrix | axis and angle (15.10) |
| Skeletons and hierarchies | product along the chain | change of basis (8.6) |
| Lighting | dot products with the normal | projection (9.3) |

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

% A matrix, one row per line, with the columns aligned.
function s = showm(A, digits)
  if nargin < 2, digits = 4; end
  if size(A, 2) == 0, s = '[no columns]'; return, end
  width = zeros(1, size(A, 2));
  for i = 1:size(A, 1)
    for j = 1:size(A, 2), width(j) = max(width(j), length(num(A(i, j), digits))); end
  end
  s = '';
  for i = 1:size(A, 1)
    if i > 1, s = [s sprintf('\n')]; end
    s = [s '['];
    for j = 1:size(A, 2)
      t = num(A(i, j), digits);
      s = [s ' ' repmat(' ', 1, width(j) - length(t) + (j > 1)) t];
    end
    s = [s ' ]'];
  end
end
```

```matlab
shift = @(x, y) [1 0 x; 0 1 y; 0 0 1];
turn = @(a) [cos(a), -sin(a), 0; sin(a), cos(a), 0; 0 0 1];
M = shift(2, 1) * turn(pi / 2) * shift(-2, -1);
shape = [2 1 1; 3 1 1; 3 1.5 1; 2 1.5 1]';
moved = M * shape;
figure('Position', [100 100 600 600])
fill(shape(1, :), shape(2, :), '#2a78d6', 'FaceAlpha', 0.3, 'DisplayName', 'before'), hold on
fill(moved(1, :), moved(2, :), '#eb6834', 'FaceAlpha', 0.3, 'DisplayName', 'after')
plot(2, 1, 'o', 'Color', '#000000', 'DisplayName', 'centre of the turn')
axis equal, xlim([0 4]), ylim([0 3]), grid on, legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

Add a coordinate equal to 1: translations become matrices.

$$\begin{bmatrix}x'\\y'\\1\end{bmatrix} = T_{c}\,R_\theta\,T_{-c}\begin{bmatrix}x\\y\\1\end{bmatrix} \tag{1}$$

Read from the right: bring the centre to the origin, turn, put it back.

## Compute

```matlab
image_of = M * [3; 1; 1];
fprintf('M =\n%s\n', showm(M))
fprintf('(3, 1) goes to %s\n', show(image_of(1:2), 2))
```

```text
M =
[ 0  -1   3 ]
[ 1   0  -1 ]
[ 0   0   1 ]
(3, 1) goes to [2 2]
```

## Check

```matlab
p1 = M * [3; 1; 1];
c = M * [2; 1; 1];
check(abs(p1(1) - 2) < 1e-9 && abs(p1(2) - 2) < 1e-9 && abs(c(1) - 2) < 1e-9 && abs(c(2) - 1) < 1e-9, 'centre fixed')
disp('one matrix for the whole movement')
```

```text
one matrix for the whole movement
```

### Answer

By composing three matrices: translate to the origin, rotate, translate back.

## Limits

Bending a shape is not linear: it is approximated by many small pieces, each with its own matrix.
