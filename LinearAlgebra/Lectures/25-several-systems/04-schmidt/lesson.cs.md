# 25.4 The Schmidt decomposition is an SVD

**Question.** How entangled is $\cos\theta|00\rangle + \sin\theta|11\rangle$, and any other two-qubit state?

**You need:** 25.3, 17.3. **You get:** a number for entanglement.

## The picture

```ndsharp
var th = Linspace(0, 90, 91);
double Entropy(double[] p) => -p.Where(v => v > 1e-15).Sum(v => v * Log2(v));
NewFigure(8, 4.5);
Plot(th, th.Map(d => Entropy([Pow(Cos(Radians(d)), 2), Pow(Sin(Radians(d)), 2)])), Blue, 2);
XLabel("θ, degrees"); YLabel("entanglement, bits");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

The SVD of the amplitude table $C = U\Sigma V^\dagger$ gives

$$|\psi\rangle = \sum_k \sigma_k |u_k\rangle|v_k\rangle, \qquad \sum\sigma_k^2 = 1 \tag{1}$$

The entropy $S = -\sum \sigma_k^2\log_2\sigma_k^2$ is 0 for products and 1 bit for a Bell state.

## Compute

```ndsharp
var C = Matrix([0.5, 0.5], [0.5, -0.1]);
var total = Sqrt(C.Cast<double>().Sum(v => v * v));
C = Scale(1 / total, C);
var sigma = Svd(C).S;
Console.WriteLine($"Schmidt coefficients {Show(sigma, "0.####")}");
Console.WriteLine($"entanglement {Entropy(sigma.Map(v => v * v)):0.####} bits");
```

```text
Schmidt coefficients [0.8983 0.4394]
entanglement 0.7079 bits
```

## Check

```ndsharp
Check(Abs(sigma.Sum(v => v * v) - 1) < 1e-12, "normalised");
var (U, S, Vt) = Svd(C);
var rebuilt = new double[2, 2];
for (int k = 0; k < 2; k++) rebuilt = Add(rebuilt, Scale(S[k], Outer(Column(U, k), Row(Vt, k))));
Check(Subtract(rebuilt, C).Cast<double>().All(v => Abs(v) < 1e-12), "decomposition");
Console.WriteLine("singular values measure entanglement");
```

```text
singular values measure entanglement
```

### Answer

The singular values of the table tell: here $H(\cos^2\theta)$ bits, at most 1.

## Limits

The library `Svd` is for real tables; for complex ones take the eigenvalues of $CC^\dagger$.

## Exercises

1. Schmidt coefficients of a Bell state?
2. Largest number of terms for a qubit and a qutrit?

### Solutions

1. $1/\sqrt2$ twice.
2. Two.

## Summary

- Any two-part state is a short sum of paired orthogonal states.
