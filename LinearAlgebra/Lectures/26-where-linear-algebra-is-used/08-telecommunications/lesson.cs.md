# 26.8 Telecommunications

**Question.** Two antennas send, two receive, and the signals mix. How are they separated?

**You need:** 5.1, 12.9, 17.8.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Several antennas (MIMO) | complex channel matrix | solve, SVD (17.3) |
| Sharing frequencies (OFDM) | Fourier matrix | FFT (19.5) |
| Orthogonal codes for many users | orthogonal matrix | projection (10.1) |
| Channel equalisation | convolution matrix | least squares (10.6) |

## The picture

```ndsharp
var I = Complex.ImaginaryOne;
var H = ComplexMatrix([1, 0.5 * I], [0.4 * I, 0.9]);
Complex[] sent = [1 + I, -1 + I];
Seed(8);
var received = Multiply(H, sent).Map(z => z + 0.05 * new Complex(Randn(), Randn()));
var recovered = Solve(H, received);
NewFigure(6, 6);
Plot(Real(sent), Imag(sent), Black, style: "o", markerSize: 10, label: "sent");
Plot(Real(received), Imag(received), Orange, style: "x", markerSize: 10, label: "received");
Plot(Real(recovered), Imag(recovered), Blue, style: "x", markerSize: 8, label: "recovered");
AxisEqual(); XLim(-2.5, 2.5); YLim(-2.5, 2.5); Grid(); Legend("lower right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$y = Hx + \text{noise} \tag{1}$$

with complex entries: each path attenuates and shifts the phase. If $H$ is known, solve; the noise is amplified by at most the condition number of $H$.

## Compute

```ndsharp
Console.WriteLine($"recovered {Cx(recovered, "0.##")}");
var decided = recovered.Map(z => new Complex(Sign(z.Real), Sign(z.Imaginary)));
Console.WriteLine($"decided   {Cx(decided)}");
```

```text
recovered [1.02+1.04i  -1.08+0.93i]
decided   [1+i  -1+i]
```

## Check

```ndsharp
Check(decided.Map(sent, (a, b) => (a - b).Magnitude).Max() == 0, "all symbols right");
Console.WriteLine("two streams on the same frequency");
```

```text
two streams on the same frequency
```

### Answer

By solving the $2\times2$ complex system and then rounding to the nearest symbol.

## Limits

The channel must be estimated, it changes in time, and with nearly parallel columns the two streams cannot be told apart.
