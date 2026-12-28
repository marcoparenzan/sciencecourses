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

```ndsharp
double[,] P = Matrix([0.9, 0.5], [0.1, 0.5]);
var days = Arange(0, 11);
NewFigure(7, 4.5);
Plot(days, days.Map(k => Multiply(Power(P, (int)k), new double[] { 1, 0 })[0]), Blue, style: "o-", label: "starting sunny");
Plot(days, days.Map(k => Multiply(Power(P, (int)k), new double[] { 0, 1 })[0]), Orange, style: "o-", label: "starting rainy");
XLabel("days later"); YLabel("probability of sun"); Legend("lower right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$p_{k+1} = P p_k, \qquad P = \begin{bmatrix}0.9&0.5\\0.1&0.5\end{bmatrix} \tag{1}$$

Columns sum to 1, so 1 is an eigenvalue; the other is $0.4$, and its part dies out.

## Compute

```ndsharp
var (w, V) = Eig(P);
var steady = Real(Column(V, 0));
steady = steady.Map(v => v / steady.Sum());
Console.WriteLine($"eigenvalues {Cx(w, "0.###")}, steady state {Show(steady, "0.####")}");
```

```text
eigenvalues [1  0.4], steady state [0.8333 0.1667]
```

## Check

```ndsharp
Check(Abs(steady[0] - 5.0 / 6) < 1e-9, "five sixths");
Check(Abs(w[1].Real - 0.4) < 1e-9, "0.4");
Console.WriteLine("five days out of six");
```

```text
five days out of six
```

### Answer

Five out of six, whatever today is.

## Limits

A Markov chain remembers only the present; real weather has longer memory.
