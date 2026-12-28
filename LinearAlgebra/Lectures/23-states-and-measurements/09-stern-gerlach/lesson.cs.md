# 23.9 Spin and the Stern-Gerlach experiment

**Question.** Atoms leave a magnet "spin up", then pass a second magnet tilted by $\theta$. What fraction goes up again?

**You need:** 23.5, 23.6. **You get:** spin measurements along any direction.

## The picture

```ndsharp
var th = Linspace(0, 180, 181);
NewFigure(8, 4.5);
Plot(th, th.Map(d => Pow(Cos(Radians(d) / 2), 2)), Blue, 2, label: "quantum: cos²(θ/2)");
Plot(th, th.Map(d => 1 - d / 180), Gray, style: "--", label: "a naive straight line");
XLabel("tilt θ, degrees"); YLabel("fraction up"); Legend("upper right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

The spin along the unit direction $n$ is $S_n = \tfrac\hbar2(n_xX + n_yY + n_zZ)$, with eigenvalues $\pm\hbar/2$. The up state along $n$ is the Bloch point $n$, so

$$p(\text{up}) = |\langle n|0\rangle|^2 = \cos^2\tfrac\theta2 = \frac{1 + \cos\theta}{2} \tag{1}$$

## Compute

```ndsharp
var X = ComplexMatrix([0, 1], [1, 0]); var Z = ComplexMatrix([1, 0], [0, -1]);
double t = Radians(60);
var Sn = Add(Scale(Sin(t), X), Scale(Cos(t), Z));
var (w, V) = EigHermitian(Sn);
var p = Pow(Inner(Column(V, 0), [1, 0]).Magnitude, 2);
Console.WriteLine($"eigenvalues (in units ħ/2) {Show(w, "0.##")}, fraction up {p:0.####}");
```

```text
eigenvalues (in units ħ/2) [1 -1], fraction up 0.75
```

## Check

```ndsharp
Check(Abs(p - 0.75) < 1e-9, "cos^2 30");
Check(Abs(w[0] - 1) < 1e-9 && Abs(w[1] + 1) < 1e-9, "two spots");
Console.WriteLine("three quarters");
```

```text
three quarters
```

### Answer

$\cos^2(\theta/2)$: for $60^\circ$, three quarters.

## Limits

This is spin one half. Larger spins give more spots and larger matrices.

## Exercises

1. Second magnet at $90^\circ$?
2. Up along $z$, then $x$, then $z$ again: fraction up in the last?

### Solutions

1. Half.
2. Half: the $x$ measurement forgot $z$.

## Summary

- A magnet asks "up or down along this direction?" and only those two answers exist.
