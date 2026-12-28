# 26.7 Control systems

**Question.** Which feedback keeps an inverted pendulum upright?

**You need:** 15.6, 15.7, 14.8.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Model of the machine | state matrix A | linearisation |
| Is it stable? | A | eigenvalues (15.7) |
| Can it be steered? | [B AB A²B …] | rank (6.4) |
| Choose the behaviour | A − BK | eigenvalue placement |
| Estimate hidden states | observability matrix | rank and least squares (10.6) |

## The picture

```ndsharp
double[,] A = Matrix([0, 1], [9.81, 0]);
double[] B = [0, 1], gain = [13.81, 4];
var Acl = Subtract(A, Outer(B, gain));
var t = Linspace(0, 3, 150);
NewFigure(8, 4.5);
Plot(t, t.Map(s => Multiply(Expm(Scale(s, A)), new double[] { 0.1, 0 })[0]).Map(v => Min(v, 1.0)), Orange, 2, label: "no control: falls");
Plot(t, t.Map(s => Multiply(Expm(Scale(s, Acl)), new double[] { 0.1, 0 })[0]), Blue, 2, label: "with feedback");
XLabel("seconds"); YLabel("angle, rad"); YLim(-0.05, 0.6); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$x' = Ax + Bu, \qquad u = -Kx \;\Rightarrow\; x' = (A - BK)x \tag{1}$$

The pendulum has an eigenvalue $+\sqrt{9.81}$: unstable. With $K = (13.81, 4)$ both eigenvalues become $-2$.

## Compute

```ndsharp
Console.WriteLine($"open loop   {Cx(Eig(A).Values, "0.###")}");
Console.WriteLine($"closed loop {Cx(Eig(Acl).Values, "0.###")}");
Console.WriteLine($"rank of [B AB]: {MatrixRank(FromColumns(B, Multiply(A, B)))}");
```

```text
open loop   [3.132  -3.132]
closed loop [-2  -2]
rank of [B AB]: 2
```

## Check

```ndsharp
Check(Eig(A).Values[0].Real > 3, "unstable without control");
Check(Eig(Acl).Values.All(z => Abs(z.Real + 2) < 1e-4), "both at -2");
Check(MatrixRank(FromColumns(B, Multiply(A, B))) == 2, "controllable");
Console.WriteLine("stabilised");
```

```text
stabilised
```

### Answer

$u = -(13.81\,\theta + 4\,\theta')$.

## Limits

The model is the linearisation near the upright position; motors have limits and sensors have noise.
