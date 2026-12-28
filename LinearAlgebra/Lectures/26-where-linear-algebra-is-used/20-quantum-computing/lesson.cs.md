# 26.20 Quantum computing

**Question.** Which two gates create two entangled qubits from 00?

**You need:** 18.4, 18.7, 18.9.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| State of n qubits | vector of 2ⁿ complex amplitudes | unit vectors (18.1) |
| Gates | unitary matrices | composition (18.4) |
| Measurement | projectors | squared amplitudes (18.6) |
| Quantum algorithms | Fourier matrix | quantum Fourier transform (19.4) |

## The picture

```ndsharp
double s = Sqrt(0.5);
var H = Matrix([s, s], [s, -s]);
var first = new double[4, 4];                      // H on the first qubit, nothing on the second
for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) first[i, j] = i % 2 == j % 2 ? H[i / 2, j / 2] : 0;
var cnot = Matrix([1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]);
var state = Multiply(cnot, Multiply(first, new double[] { 1, 0, 0, 0 }));
NewFigure(7, 4);
Bar([0, 1, 2, 3], state.Map(a => a * a), color: Blue);
XLabel("outcome: 00, 01, 10, 11"); YLabel("probability"); YLim(0, 1);
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

A Hadamard on the first qubit, then a controlled NOT:

$$|00\rangle \;\to\; \tfrac{1}{\sqrt2}\big(|00\rangle + |10\rangle\big) \;\to\; \tfrac1{\sqrt2}\big(|00\rangle + |11\rangle\big) \tag{1}$$

The result is not a product of one state per qubit: the two are **entangled**.

## Compute

```ndsharp
Console.WriteLine($"amplitudes {Show(state, "0.####")}");
var amplitudes = Matrix([state[0], state[1]], [state[2], state[3]]);
Console.WriteLine($"singular values of the 2x2 table: {Show(Svd(amplitudes).S, "0.####")}");
```

```text
amplitudes [0.7071 0 0 0.7071]
singular values of the 2x2 table: [0.7071 0.7071]
```

## Check

```ndsharp
Check(Abs(state[0] - s) < 1e-12 && Abs(state[3] - s) < 1e-12 && state[1] == 0 && state[2] == 0, "Bell state");
Check(Svd(amplitudes).S.Count(v => v > 1e-9) == 2, "two singular values: entangled");
Console.WriteLine("entangled");
```

```text
entangled
```

### Answer

A Hadamard gate followed by a controlled NOT.

## Limits

A simulation like this needs memory that doubles with each qubit.
