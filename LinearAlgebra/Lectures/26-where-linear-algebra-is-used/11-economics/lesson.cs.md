# 26.11 Economics

**Question.** Two industries use each other's products. How much must each produce to leave 50 and 30 units for consumers?

**You need:** 5.5, 14.4.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Input-output of an economy | consumption matrix | solve with I − A (5.5) |
| Prices that clear markets | exchange matrix | eigenvector (13.1) |
| Best mix under constraints | constraint matrix | linear programming |
| Trends and forecasts | design matrix | least squares (10.6) |

## The picture

```ndsharp
double[,] A = Matrix([0.2, 0.3], [0.4, 0.1]);
double[] demand = [50, 30];
var rounds = new List<double[]> { demand };
for (int k = 0; k < 8; k++) rounds.Add(demand.Map(Multiply(A, rounds[^1]), (d, u) => d + u));
NewFigure(7, 4.5);
var step = Arange(rounds.Count);
Plot(step, rounds.Select(v => v[0]).ToArray(), Blue, style: "o-", label: "industry 1");
Plot(step, rounds.Select(v => v[1]).ToArray(), Orange, style: "o-", label: "industry 2");
XLabel("rounds of orders"); Legend("lower right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

Producing $x$ consumes $Ax$. What is left must meet the demand:

$$(I - A)x = d, \qquad x = d + Ad + A^2d + \cdots \tag{1}$$

The series converges because $\rho(A) < 1$.

## Compute

```ndsharp
var x = Solve(Subtract(Identity(2), A), demand);
Console.WriteLine($"production {Show(x, "0.###")}");
```

```text
production [90 73.333]
```

## Check

```ndsharp
Check(Abs(x[0] - 90) < 1e-9 && Abs(x[1] - 220.0 / 3) < 1e-9, "90 and 73.33");
Check(Eig(A).Values[0].Magnitude < 1, "productive economy");
Console.WriteLine("demand met");
```

```text
demand met
```

### Answer

90 and 73.33 units.

## Limits

Fixed proportions, no capacity limits and no prices: a first model.
