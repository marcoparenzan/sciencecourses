# 25.2 Operators on composite systems

**Question.** How does one write "apply $X$ to the first qubit only"?

**You need:** 25.1. **You get:** Kronecker products of matrices.

## The picture

```ndsharp
double[,] X = Matrix([0, 1], [1, 0]), H = Matrix([1, 1], [1, -1]), I2 = Identity(2);
var shown = new[] { ("X ⊗ I", Kron(X, I2)), ("I ⊗ X", Kron(I2, X)), ("H ⊗ H", Kron(H, H)) };
NewFigure(10, 3.5);
for (int k = 0; k < 3; k++)
{
    Subplot(1, 3, k + 1);
    var M = shown[k].Item2;
    Image(Arange(4).Map(i => Row(M, (int)i)), 0, 4, 0, 4, topFirst: true, min: -1, max: 1);
    AxisEqual(); Title(shown[k].Item1);
}
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$(A\otimes B)(a\otimes b) = (Aa)\otimes(Bb), \qquad (A\otimes B)(C\otimes D) = AC\otimes BD \tag{1}$$

"On the first only" is $A\otimes I$; on the second $I\otimes B$. They always commute.

## Compute

```ndsharp
Console.WriteLine("X ⊗ I =\n" + Show(Kron(X, I2)));
var moved = Multiply(Kron(X, I2), new double[] { 1, 0, 0, 0 });
Console.WriteLine($"(X ⊗ I)|00> = {Show(moved, "0")}");
```

```text
X ⊗ I =
[ 0  0  1  0 ]
[ 0  0  0  1 ]
[ 1  0  0  0 ]
[ 0  1  0  0 ]
(X ⊗ I)|00> = [0 0 1 0]
```

## Check

```ndsharp
Check(moved.SequenceEqual(new double[] { 0, 0, 1, 0 }), "|10>");
var left = Multiply(Kron(X, I2), Kron(I2, H));
var right = Multiply(Kron(I2, H), Kron(X, I2));
Check(Subtract(left, right).Cast<double>().All(v => v == 0) && Subtract(left, Kron(X, H)).Cast<double>().All(v => v == 0), "they commute");
Console.WriteLine("X ⊗ I");
```

```text
X ⊗ I
```

### Answer

As the $4\times4$ matrix $X\otimes I$.

## Limits

A two-qubit gate like CNOT is not of the form $A\otimes B$.

## Exercises

1. $\operatorname{tr}(A\otimes B)$?
2. Eigenvalues of $Z\otimes Z$?

### Solutions

1. $\operatorname{tr}A\,\operatorname{tr}B$.
2. $1, -1, -1, 1$.

## Summary

- Local operations are $A\otimes I$ and $I\otimes B$.
