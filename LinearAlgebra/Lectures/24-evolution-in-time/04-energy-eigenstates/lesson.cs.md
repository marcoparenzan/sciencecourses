# 24.4 Energy eigenstates and phases

**Question.** Which states do not appear to change?

**You need:** 24.3, 14.1. **You get:** stationary states and beats.

## The picture

```ndsharp
var H = ComplexMatrix([2, 1], [1, 2]);
var (E, V) = EigHermitian(H);
var I = Complex.ImaginaryOne;
var t = Linspace(0, 8, 300);
double P0(Complex[] start, double s) => Pow(Multiply(Expm(Scale(-I * s, H)), start)[0].Magnitude, 2);
NewFigure(8, 4.5);
Plot(t, t.Map(s => P0(Column(V, 0), s)), Blue, 2, label: "start in an eigenstate");
Plot(t, t.Map(s => P0([1, 0], s)), Orange, 2, label: "start in |0>");
XLabel("t"); YLabel("probability of 0"); YLim(0, 1.2); Legend("lower left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

If $H|E\rangle = E|E\rangle$ then $U(t)|E\rangle = e^{-iEt/\hbar}|E\rangle$: a global phase, **stationary**. In general

$$|\psi(t)\rangle = \sum_k c_k e^{-iE_kt/\hbar}|E_k\rangle \tag{1}$$

and only energy **differences** show: beats at $\omega = (E_1 - E_2)/\hbar$.

## Compute

```ndsharp
Console.WriteLine($"energies {Show(E, "0.##")}");
var period = 2 * PI / (E[0] - E[1]);
Console.WriteLine($"beat period {period:0.####}");
```

```text
energies [3 1]
beat period 3.1416
```

## Check

```ndsharp
Check(Abs(P0(Column(V, 0), 3.3) - 0.5) < 1e-9, "stationary");
Check(Abs(P0([1, 0], period) - 1) < 1e-9 && P0([1, 0], period / 2) < 1e-9, "back after a period, gone after half");
Console.WriteLine("period pi");
```

```text
period pi
```

### Answer

The eigenstates of $H$: they only acquire a phase.

## Limits

With many incommensurate energies the state need not return in any short time.

## Exercises

1. Effect of adding $cI$ to $H$?
2. $\langle H\rangle$ over time?

### Solutions

1. A global phase: none observable.
2. Constant.

## Summary

- Energies give the frequencies; eigenstates stand still.
