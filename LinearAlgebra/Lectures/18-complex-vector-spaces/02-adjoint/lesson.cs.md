# 18.2 The adjoint

**Question.** Which matrix moves $A$ from one side of the inner product to the other?

**You need:** 18.1, 5.5. **You get:** $A^\dagger$.

## The picture

For $1\times1$ it is the conjugate: the mirror image.

```ndsharp
Complex a = new(1, 2);
NewFigure(6, 6);
Arrow(a, Blue, "a"); Arrow(Complex.Conjugate(a), Orange, "adjoint of a");
Plot([-1, 3], [0, 0], Gray);
AxisEqual(); XLim(-1, 3); YLim(-2.5, 2.5); Grid(); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$A^\dagger = \bar A^\mathsf{T}, \qquad \langle u, Av\rangle = \langle A^\dagger u, v\rangle \tag{1}$$

$$(AB)^\dagger = B^\dagger A^\dagger, \qquad (A^\dagger)^\dagger = A \tag{2}$$

## Compute

```ndsharp
var I = Complex.ImaginaryOne;
var A = ComplexMatrix([1 + 2 * I, 3], [I, 4 - I]);
Console.WriteLine("A =\n" + Show(A));
Console.WriteLine("adjoint =\n" + Show(Adjoint(A)));
```

```text
A =
[ 1+2i    3 ]
[    i  4-i ]
adjoint =
[ 1-2i   -i ]
[    3  4+i ]
```

## Check

```ndsharp
Complex[] u = [1, I], v = [2 - I, 3];
var left = Inner(u, Multiply(A, v));
var right = Inner(Multiply(Adjoint(A), u), v);
Console.WriteLine($"{Cx(left)} and {Cx(right)}");
Check((left - right).Magnitude < 1e-12, "moves across");
```

```text
12-10i and 12-10i
```

### Answer

The conjugate transpose $A^\dagger$.

## Limits

In other inner products (9.8) the adjoint is a different matrix.

## Exercises

1. Adjoint of $iI$?
2. Is $A^\dagger A$ Hermitian?

### Solutions

1. $-iI$.
2. Yes.

## Summary

- The adjoint is transpose plus conjugate.
