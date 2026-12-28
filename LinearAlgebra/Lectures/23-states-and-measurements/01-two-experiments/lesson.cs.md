# 23.1 Two experiments that ordinary probability does not explain

**Question.** Light passes a vertical polariser and is then blocked by a horizontal one. How can adding a third filter between them let light through?

**You need:** 9.5, 3.4. **You get:** why probabilities are not enough.

## The picture

A polariser projects onto its axis. Projections in different orders give different results.

```ndsharp
double[] Axis(double degrees) => [Cos(Radians(degrees)), Sin(Radians(degrees))];
double[,] P(double degrees) => Outer(Axis(degrees), Axis(degrees));
var light = Axis(90);
var two = Multiply(P(0), light);
var mid = Multiply(P(45), light);
var three = Multiply(P(0), mid);
NewFigure(6, 6);
Arrow(light, Black, "after the first filter"); Arrow(mid, Blue, "after the 45° filter"); Arrow(three, Orange, "after the last");
AxisEqual(); XLim(-0.2, 1.2); YLim(-0.2, 1.2); Grid(); Legend("upper right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

The light field is a vector; a polariser keeps the part along its axis $a$:

$$E \mapsto (a a^\mathsf{T})E, \qquad \text{intensity} = |E|^2 \tag{1}$$

The same holds one photon at a time: then $|E|^2$ is the **probability** that the photon passes. The second experiment, two slits, says the same thing: close one slit and some dark places light up.

## Compute

```ndsharp
Console.WriteLine($"two filters:   intensity {Dot(two, two):0.###}");
Console.WriteLine($"three filters: intensity {Dot(three, three):0.###}");
Complex wave1 = 1, wave2 = -1;
Console.WriteLine($"two slits at a dark point: |a+b|^2 = {Pow((wave1 + wave2).Magnitude, 2)}, |a|^2 + |b|^2 = {Pow(wave1.Magnitude, 2) + Pow(wave2.Magnitude, 2)}");
```

```text
two filters:   intensity 0
three filters: intensity 0.25
two slits at a dark point: |a+b|^2 = 0, |a|^2 + |b|^2 = 2
```

## Check

```ndsharp
Check(Dot(two, two) < 1e-20 && Abs(Dot(three, three) - 0.25) < 1e-12, "0 and a quarter");
Check(Subtract(Multiply(P(0), P(45)), Multiply(P(45), P(0))).Cast<double>().Any(v => Abs(v) > 0.1), "order matters");
Console.WriteLine("amplitudes add before squaring");
```

```text
amplitudes add before squaring
```

### Answer

Each filter projects onto its own axis: from $90^\circ$ to $45^\circ$ to $0^\circ$ something survives at each step, a quarter in all.

## Limits

Classical waves explain the intensities. What they do not explain is that single photons, one by one, build up the same figures.

## Exercises

1. With the middle filter at $30^\circ$?
2. With many filters, turning a little each time?

### Solutions

1. $\cos^2 60^\circ\cos^2 30^\circ = 3/16$.
2. Almost all the light arrives, rotated.

## Summary

- Add amplitudes first, square after: that allows cancellation.
