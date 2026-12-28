# 25.8 Teleportation

**Question.** How can the state of a qubit be moved using a shared pair and two ordinary bits?

**You need:** 25.6, 25.7. **You get:** a protocol, line by line.

## The picture

Before the correction Bob's qubit is one of four; after it, always the original.

```ndsharp
var I = Complex.ImaginaryOne;
Complex[] psi = [0.6, 0.8 * I];
var X = ComplexMatrix([0, 1], [1, 0]); var Z = ComplexMatrix([1, 0], [0, -1]); var One = ToComplex(Identity(2));
var H = Scale(Sqrt(0.5), ComplexMatrix([1, 1], [1, -1]));
var CNOT = ComplexMatrix([1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]);
double s = Sqrt(0.5);
Complex[] bell = [s, 0, 0, s];
var state = Multiply(Kron(Kron(H, One), One), Multiply(Kron(CNOT, One), Kron(psi, bell)));
var bob = Arange(4).Map(m => { var v = new[] { state[(int)m * 2], state[(int)m * 2 + 1] }; return v.Map(z => z / Norm(v)); });
NewFigure(7, 6);
BlochSphere();
foreach (var v in bob) Point3(Bloch(v), Gray, 60);
Arrow3(Bloch(psi), Blue, label: "the state to move");
Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

Alice holds $\psi$ and half of a Bell pair. After CNOT and $H$ on her two qubits,

$$\tfrac12\sum_{m_1m_2}|m_1m_2\rangle\otimes X^{m_2}Z^{m_1}|\psi\rangle \tag{1}$$

She measures, sends $m_1m_2$, Bob applies $Z^{m_1}X^{m_2}$.

## Compute

```ndsharp
for (int m = 0; m < 4; m++)
{
    var v = bob[m];
    if ((m & 1) == 1) v = Multiply(X, v);
    if ((m & 2) == 2) v = Multiply(Z, v);
    Console.WriteLine($"m = {m >> 1}{m & 1}: Bob has {Cx(v, "0.###")}");
}
```

```text
m = 00: Bob has [0.6  0.8i]
m = 01: Bob has [0.6  0.8i]
m = 10: Bob has [0.6  0.8i]
m = 11: Bob has [0.6  0.8i]
```

## Check

```ndsharp
for (int m = 0; m < 4; m++)
{
    var v = bob[m];
    if ((m & 1) == 1) v = Multiply(X, v);
    if ((m & 2) == 2) v = Multiply(Z, v);
    Check(Abs(Inner(psi, v).Magnitude - 1) < 1e-12, "the original state");
}
Console.WriteLine("teleported in all four cases");
```

```text
teleported in all four cases
```

### Answer

Alice measures her two qubits jointly and sends the two bits; Bob applies the matching correction.

## Limits

Nothing travels faster than the two bits, and the original is destroyed: states cannot be copied.

## Exercises

1. What has Bob before receiving the bits?
2. Why can the state not be cloned?

### Solutions

1. The mixture $I/2$.
2. Cloning would not be linear.

## Summary

- Entanglement plus two bits carries one qubit.
