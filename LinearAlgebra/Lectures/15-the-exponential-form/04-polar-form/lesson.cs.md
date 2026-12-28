# 15.4 The polar form r·e^(iθ)

**Question.** What is $(1+i)^{20}$?

**You need:** 15.3, 12.6. **You get:** the form in which products are easy.

## The picture

```ndsharp
var a = new Complex(1, 1);
var powers = Arange(9).Map(k => Complex.Pow(a, (int)k));
NewFigure(6, 6);
Plot(Real(powers), Imag(powers), Blue, style: "o-", label: "powers of 1+i");
AxisEqual(); Grid(); Legend("lower right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$z = r e^{i\theta}, \qquad r = |z|,\ \theta = \arg z \tag{1}$$

$$z_1 z_2 = r_1 r_2 e^{i(\theta_1+\theta_2)}, \qquad z^n = r^n e^{in\theta} \tag{2}$$

Here $1+i = \sqrt2 e^{i\pi/4}$, so $(1+i)^{20} = 2^{10}e^{5\pi i} = -1024$.

## Compute

```ndsharp
var polar = Complex.FromPolarCoordinates(Pow(a.Magnitude, 20), 20 * a.Phase);
Console.WriteLine($"r = {a.Magnitude:0.####}, theta = {Degrees(a.Phase)} degrees");
Console.WriteLine($"(1+i)^20 = {Cx(polar, "0.######")}");
```

```text
r = 1.4142, theta = 45 degrees
(1+i)^20 = -1024
```

## Check

```ndsharp
Complex product = 1;
for (int k = 0; k < 20; k++) product *= a;
Check(product == -1024, "twenty products");
Check((polar - product).Magnitude < 1e-9, "polar form agrees");
Console.WriteLine("-1024");
```

```text
-1024
```

### Answer

$-1024$.

## Limits

Sums are not easy in polar form: convert to $a+bi$ to add.

## Exercises

1. $\ln$ of $-1$?
2. Is it unique?

### Solutions

1. $i\pi$.
2. No: add any multiple of $2\pi i$.

## Summary

- Polar form turns products into sums of angles.
