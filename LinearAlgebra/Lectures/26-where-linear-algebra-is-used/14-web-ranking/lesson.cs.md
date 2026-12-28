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

```ndsharp
// column j: where a reader on page j goes. 1 -> 2,3,4; 2 -> 3,4; 3 -> 1; 4 -> 1,3
var L = Matrix([0, 0, 1, 0.5], [1.0 / 3, 0, 0, 0], [1.0 / 3, 0.5, 0, 0.5], [1.0 / 3, 0.5, 0, 0]);
var G = L.Clone() as double[,];
for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) G[i, j] = 0.85 * L[i, j] + 0.15 / 4;
double[] rank = [0.25, 0.25, 0.25, 0.25];
for (int k = 0; k < 60; k++) rank = Multiply(G, rank);
NewFigure(7, 4);
Bar([1, 2, 3, 4], rank, color: Blue);
XLabel("page"); YLim(0, 0.45);
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

A reader follows a link with probability 0.85, otherwise jumps anywhere. The share of time on each page is the vector with

$$G r = r \tag{1}$$

an eigenvector with eigenvalue 1, found by repeated multiplication.

## Compute

```ndsharp
Console.WriteLine($"ranks {Show(rank, "0.####")}");
```

```text
ranks [0.3682 0.1418 0.288 0.2021]
```

## Check

```ndsharp
Check(Norm(Multiply(G, rank).Map(rank, (a, b) => a - b)) < 1e-9, "G r = r");
Check(Abs(rank.Sum() - 1) < 1e-9 && ArgMax(rank) == 0, "page 1 wins");
Console.WriteLine("page 1 first");
```

```text
page 1 first
```

### Answer

Page 1, then page 3: page 3 receives more links, but page 1 gets all the readers of page 3.

## Limits

Real search engines combine many more signals than links.
