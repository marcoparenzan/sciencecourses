# 25.9 Deutsch-Jozsa and Grover

**Question.** How many queries find one marked item among 64?

**You need:** 25.7, 9.6. **You get:** two algorithms as rotations and interference.

## The picture

Grover is two mirrors, so a rotation.

```ndsharp
int N = 64, marked = 42;
var state = Arange(N).Map(_ => 1 / Sqrt(N));
var success = new List<double> { Pow(state[marked], 2) };
for (int k = 0; k < 12; k++)
{
    state[marked] = -state[marked];
    double mean = state.Average();
    state = state.Map(v => 2 * mean - v);
    success.Add(Pow(state[marked], 2));
}
NewFigure(8, 4.5);
Plot(Arange(success.Count), success.ToArray(), Blue, style: "o-");
XLabel("queries"); YLabel("probability of the marked item");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

Each step reflects in the marked direction, then about the uniform state: two mirrors make a rotation by $2\theta$, with $\sin\theta = 1/\sqrt N$. So

$$p_k = \sin^2\big((2k+1)\theta\big) \tag{1}$$

best near $k = \tfrac\pi4\sqrt N$. **Deutsch-Jozsa**: a Hadamard, one query, a Hadamard tell a constant $f$ from a balanced one, since the amplitude of $|0\rangle$ is the average of $(-1)^{f(x)}$.

## Compute

```ndsharp
int best = success.IndexOf(success.Max());
Console.WriteLine($"best after {best} queries: {success[best]:0.####}");
double Zero(Func<int, int> f) => Enumerable.Range(0, 8).Sum(x => f(x) == 0 ? 1.0 : -1.0) / 8;
Console.WriteLine($"Deutsch-Jozsa, amplitude of 0: constant {Zero(_ => 1)}, balanced {Zero(x => x % 2)}");
```

```text
best after 6 queries: 0.9966
Deutsch-Jozsa, amplitude of 0: constant -1, balanced 0
```

## Check

```ndsharp
double th = Asin(1 / Sqrt(N));
for (int k = 0; k <= 12; k++) Check(Abs(success[k] - Pow(Sin((2 * k + 1) * th), 2)) < 1e-12, "formula");
Check(best == 6 && success[best] > 0.99, "six queries");
Check(Abs(Zero(_ => 1)) == 1 && Zero(x => x % 2) == 0, "one query decides");
Console.WriteLine("six instead of about 32");
```

```text
six instead of about 32
```

### Answer

Six, with success above 99 %; an ordinary search needs about 32 on average.

## Limits

The speed-up is quadratic, not exponential, and querying too long makes the result worse.

## Exercises

1. Queries for a million items?
2. What happens at 12 queries here?

### Solutions

1. About $785$.
2. The probability is low again: the rotation has overshot.

## Summary

- Arrange interference so wrong answers cancel.
