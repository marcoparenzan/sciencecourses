# 25.3 Product states and entangled states

**Question.** Is $(|00\rangle + |11\rangle)/\sqrt2$ a state of qubit A together with a state of qubit B?

**You need:** 25.1, 11.1. **You get:** the test for entanglement.

## The picture

Arrange the four amplitudes in a $2\times2$ table. A product state has a table of rank 1.

```ndsharp
double s = Sqrt(0.5);
var product = Outer(new[] { s, s }, new[] { 1.0, 0 });
var bell = Matrix([s, 0], [0, s]);
NewFigure(8, 3.5);
Subplot(1, 2, 1); Image(Arange(2).Map(i => Row(product, (int)i)), 0, 2, 0, 2, topFirst: true, min: 0, max: 1); AxisEqual(); Title("product: rank 1");
Subplot(1, 2, 2); Image(Arange(2).Map(i => Row(bell, (int)i)), 0, 2, 0, 2, topFirst: true, min: 0, max: 1); AxisEqual(); Title("entangled: rank 2");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$|\psi\rangle = \sum_{ij} c_{ij}|i\rangle|j\rangle \text{ is a product} \iff c_{ij} = a_ib_j \iff \operatorname{rank}C = 1 \tag{1}$$

For two qubits: $\det C = 0$.

## Compute

```ndsharp
Console.WriteLine($"det of the product table {Det(product):0.###}, of the Bell table {Det(bell):0.###}");
```

```text
det of the product table 0, of the Bell table 0.5
```

## Check

```ndsharp
Check(MatrixRank(product) == 1 && MatrixRank(bell) == 2, "ranks");
Console.WriteLine("entangled");
```

```text
entangled
```

### Answer

No: its table has rank 2, so no $a$ and $b$ give it.

## Limits

This test is for pure states of two parts; for mixtures and many parts it is much harder.

## Exercises

1. Is $(|00\rangle+|01\rangle+|10\rangle+|11\rangle)/2$ entangled?
2. And with a minus on $|11\rangle$?

### Solutions

1. No: $|+\rangle|+\rangle$.
2. Yes: the determinant is not zero.

## Summary

- Entangled = amplitude table of rank above 1.
