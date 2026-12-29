# 26.14 Ranking pages and networks

**Question.** Four pages link to each other. Which is the most important?

**You need:** 13.1, 13.8.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Rank pages | link matrix | dominant eigenvector (13.8) |
| Communities in a network | graph Laplacian | second eigenvector (16.2) |
| Number of paths of length k | adjacency matrix | power (14.2) |
| Flows and bottlenecks | incidence matrix | four subspaces (7.6) |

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
% column j: where a reader on page j goes. 1 -> 2,3,4; 2 -> 3,4; 3 -> 1; 4 -> 1,3
L = [0 0 1 0.5; 1/3 0 0 0; 1/3 0.5 0 0.5; 1/3 0.5 0 0];
G = 0.85 * L + 0.15 / 4;
ranks = [0.25; 0.25; 0.25; 0.25];
for k = 1:60, ranks = G * ranks; end
figure('Position', [100 100 700 400])
bar(1:4, ranks, 'FaceColor', '#2a78d6', 'EdgeColor', 'none')
xlabel('page'), ylim([0 0.45])
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

A reader follows a link with probability 0.85, otherwise jumps anywhere. The share of time on each page is the vector with

$$G r = r \tag{1}$$

an eigenvector with eigenvalue 1, found by repeated multiplication.

## Compute

```matlab
fprintf('ranks %s\n', show(ranks, 4))
```

```text
ranks [0.3682 0.1418 0.288 0.2021]
```

## Check

```matlab
check(norm(G * ranks - ranks) < 1e-9, 'G r = r')
[~, best] = max(ranks);
check(abs(sum(ranks) - 1) < 1e-9 && best == 1, 'page 1 wins')
disp('page 1 first')
```

```text
page 1 first
```

### Answer

Page 1, then page 3: page 3 receives more links, but page 1 gets all the readers of page 3.

## Limits

Real search engines combine many more signals than links.
