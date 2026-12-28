# 25.10 The quantum Fourier transform

**Question.** How does a state with period 4 among 16 look after a Fourier transform?

**You need:** 19.4, 25.7. **You get:** period finding, the heart of Shor's algorithm.

## The picture

```ndsharp
int N = 16;
var state = Arange(N).Map(k => (int)k % 4 == 1 ? Complex.One : Complex.Zero);
double n0 = Norm(state);
state = state.Map(z => z / n0);
var F = Scale(1 / Sqrt(N), Adjoint(DftMatrix(N)));
var out_ = Multiply(F, state);
NewFigure(9, 5);
Subplot(2, 1, 1); Stem(Arange(N), Abs(state).Map(v => v * v), Blue); Title("before: period 4, starting at 1");
Subplot(2, 1, 2); Stem(Arange(N), Abs(out_).Map(v => v * v), Orange); Title("after: multiples of 16/4");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$\mathrm{QFT}\,|j\rangle = \frac1{\sqrt N}\sum_k e^{2\pi ijk/N}|k\rangle \tag{1}$$

A shift of the input only changes phases, so the output probabilities show the **period**: peaks at multiples of $N/r$. On $n$ qubits it takes about $n^2/2$ gates.

## Compute

```ndsharp
foreach (var k in Find(N, k => out_[k].Magnitude > 1e-9)) Console.WriteLine($"outcome {k}: probability {Pow(out_[k].Magnitude, 2):0.##}");
var H = Scale(Sqrt(0.5), ComplexMatrix([1, 1], [1, -1]));
var One = ToComplex(Identity(2));
var controlled = ComplexMatrix([1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, Complex.ImaginaryOne]);
var swap = ComplexMatrix([1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1]);
var circuit = Multiply(swap, Multiply(Kron(One, H), Multiply(controlled, Kron(H, One))));
```

```text
outcome 0: probability 0.25
outcome 4: probability 0.25
outcome 8: probability 0.25
outcome 12: probability 0.25
```

## Check

```ndsharp
Check(Find(N, k => out_[k].Magnitude > 1e-9).SequenceEqual(new[] { 0, 4, 8, 12 }), "multiples of 4");
Check(Subtract(circuit, Scale(0.5, Adjoint(DftMatrix(4)))).Cast<Complex>().All(z => z.Magnitude < 1e-12), "two qubits: H, controlled phase, H, swap");
Console.WriteLine("the period shows");
```

```text
the period shows
```

### Answer

Probability $\tfrac14$ on each of 0, 4, 8, 12, and nothing elsewhere.

## Limits

The amplitudes cannot be read out: one measurement gives one peak, and the period is inferred from a few.

## Exercises

1. Output for a constant state?
2. Peaks for period 2?

### Solutions

1. Only $|0\rangle$.
2. 0 and 8.

## Summary

- The QFT is the DFT matrix, built from few gates.
