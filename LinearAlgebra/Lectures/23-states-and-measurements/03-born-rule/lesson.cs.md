# 23.3 Amplitudes and the Born rule

**Question.** A qubit is in $0.6|0\rangle + 0.8i|1\rangle$. What does measuring it give?

**You need:** 23.2, 9.3. **You get:** probabilities from amplitudes.

## The picture

Simulate a thousand measurements.

```ndsharp
var I = Complex.ImaginaryOne;
Complex[] psi = [0.6, 0.8 * I];
Seed(10);
int shots = 1000, ones = Enumerable.Range(0, shots).Count(_ => Rand() < Pow(psi[1].Magnitude, 2));
NewFigure(6, 4);
Bar([0, 1], [(shots - ones) / (double)shots, ones / (double)shots], color: Blue, label: "1000 shots");
Plot([0, 1], [0.36, 0.64], Black, style: "o", markerSize: 10, label: "Born rule");
YLim(0, 0.9); XLabel("outcome"); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

**Rule 2.** Measuring in the basis $|k\rangle$ gives outcome $k$ with probability

$$p_k = |\langle k|\psi\rangle|^2 \tag{1}$$

and the state becomes $|k\rangle$ afterwards. The probabilities add to 1 because $|\psi\rangle$ has length 1 (Pythagoras).

## Compute

```ndsharp
Console.WriteLine($"p0 = {Pow(psi[0].Magnitude, 2):0.##}, p1 = {Pow(psi[1].Magnitude, 2):0.##}");
Console.WriteLine($"observed frequency of 1: {ones / (double)shots:0.###}");
```

```text
p0 = 0.36, p1 = 0.64
observed frequency of 1: 0.644
```

## Check

```ndsharp
Check(Abs(Pow(Norm(psi), 2) - 1) < 1e-12, "normalised");
Check(Abs(ones / (double)shots - 0.64) < 0.05, "frequency near the probability");
Console.WriteLine("0 with 36 %, 1 with 64 %");
```

```text
0 with 36 %, 1 with 64 %
```

### Answer

0 with probability 0.36, 1 with probability 0.64, at random each time.

## Limits

One measurement gives one bit and destroys the rest: $\alpha$ and $\beta$ cannot be read from a single copy.

## Exercises

1. Measure again at once: what?
2. Probabilities for $(1+i)|0\rangle/2 + |1\rangle/\sqrt2$?

### Solutions

1. The same outcome.
2. Both $\tfrac12$.

## Summary

- Probability is the squared modulus of the amplitude.
