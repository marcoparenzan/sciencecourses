# 23.2 A state is a unit vector

**Question.** Are $(1,0)$ and $(-1,0)$ different states? And $(1,1)/\sqrt2$ and $(1,-1)/\sqrt2$?

**You need:** 18.1. **You get:** the first rule of quantum mechanics.

## The picture

```ndsharp
double s = Sqrt(0.5);
NewFigure(6, 6);
Circle();
Arrow(1, 0, Blue, label: "|0>"); Arrow(0, 1, Orange, label: "|1>"); Arrow(s, s, Green, label: "|+>"); Arrow(s, -s, Black, label: "|->");
AxisEqual(); XLim(-1.4, 1.6); YLim(-1.4, 1.4); Legend("upper right"); Title("states with real amplitudes");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

**Rule 1.** The state of a system is a unit vector $|\psi\rangle$ of a complex space:

$$|\psi\rangle = \alpha|0\rangle + \beta|1\rangle, \qquad |\alpha|^2 + |\beta|^2 = 1 \tag{1}$$

Vectors that differ only by a factor $e^{i\gamma}$ (a **global phase**) are the same state. A **relative** phase between $\alpha$ and $\beta$ matters.

A sum like (1) is called a **superposition** of $|0\rangle$ and $|1\rangle$: a linear combination (1.3). Lesson 23.11 shows why it is not the same as not knowing which of the two we have.

## Compute

```ndsharp
var I = Complex.ImaginaryOne;
Complex[] plus = [s, s], minus = [s, -s], turned = [I * s, I * s];
Console.WriteLine($"<+|->        = {Cx(Inner(plus, minus))}");
Console.WriteLine($"|<+|i +>|^2  = {Pow(Inner(plus, turned).Magnitude, 2):0.###}");
```

```text
<+|->        = 0
|<+|i +>|^2  = 1
```

## Check

```ndsharp
Check(Inner(plus, minus).Magnitude < 1e-12, "orthogonal: completely different");
Check(Abs(Inner(plus, turned).Magnitude - 1) < 1e-12, "a phase changes nothing");
Check(Bloch(plus).Map(Bloch(turned), (a, b) => Abs(a - b)).Max() < 1e-12, "same point");
Console.WriteLine("global phase no, relative phase yes");
```

```text
global phase no, relative phase yes
```

### Answer

$(1,0)$ and $(-1,0)$ are the same state. $|+\rangle$ and $|-\rangle$ are not: they are orthogonal.

## Limits

This describes a system known as precisely as possible; partial knowledge needs 23.10.

## Exercises

1. Normalise $(1, 2i)$.
2. How many real numbers describe a qubit state?

### Solutions

1. $(1, 2i)/\sqrt5$.
2. Two: four, minus normalisation, minus phase.

## Summary

- State: unit vector up to a phase.
