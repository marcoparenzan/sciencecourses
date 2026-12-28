# 25.1 The tensor product

**Question.** How many amplitudes describe 10 qubits?

**You need:** 18.1, 3.4. **You get:** how systems are put together.

## The picture

The product of two states is a table of all products of their amplitudes.

```ndsharp
double[] a = [0.6, 0.8], b = [1, 2, 2];
b = b.Map(v => v / 3);
var table = Outer(a, b);
NewFigure(7, 4);
Image(Arange(2).Map(i => Row(table, (int)i)), 0, 3, 0, 2, topFirst: true);
XLabel("state of B"); YLabel("state of A"); Title("amplitudes of the pair"); Colorbar();
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

**Rule 5.** The space of two systems is the tensor product:

$$|a\rangle\otimes|b\rangle = (a_1b_1, a_1b_2, \dots, a_2b_1, \dots), \qquad \dim = \dim A \cdot \dim B \tag{1}$$

So $n$ qubits need $2^n$ amplitudes.

## Compute

```ndsharp
var pair = Kron(a, b);
Console.WriteLine($"a⊗b = {Show(pair, "0.###")}");
Console.WriteLine($"10 qubits: {Pow(2, 10)} amplitudes; 50 qubits: {Pow(2, 50):0.0E0}");
```

```text
a⊗b = [0.2 0.4 0.4 0.267 0.533 0.533]
10 qubits: 1024 amplitudes; 50 qubits: 1.1E15
```

## Check

```ndsharp
Check(pair.Length == 6 && Abs(Norm(pair) - 1) < 1e-12, "a unit vector of length 6");
Check(Abs(pair[4] - a[1] * b[1]) < 1e-12, "ordering");
Console.WriteLine("1024 amplitudes for 10 qubits");
```

```text
1024 amplitudes for 10 qubits
```

### Answer

$2^{10} = 1024$.

## Limits

Most vectors of the product space are *not* of the form $a\otimes b$: that is entanglement.

## Exercises

1. $|1\rangle\otimes|0\rangle$ as a vector.
2. Dimension of three qutrits?

### Solutions

1. $(0,0,1,0)$.
2. 27.

## Summary

- Dimensions multiply, they do not add.
