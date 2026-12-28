# 19.7 Filtering is multiplying in the eigenbasis

**Question.** How can a high tone be removed from a sound?

**You need:** 19.6. **You get:** filters as diagonal matrices.

## The picture

```ndsharp
int rate = 8000, n = 4096;
var time = Arange(n).Map(k => k / rate);
double low = 56.0 * rate / n, high = 512.0 * rate / n;   // whole periods in the block
var x = time.Map(t => Sin(2 * PI * low * t) + 0.5 * Sin(2 * PI * high * t));
var X = Spectrum(x);
var Y = Arange(n).Map(j => Min(j, n - j) * rate / n < 500 ? X[(int)j] : Complex.Zero);
var y = Real(InverseSpectrum(Y));
NewFigure(9, 4.5);
Plot(time[..200], x[..200], Gray, label: "both tones"); Plot(time[..200], y[..200], Blue, 2, label: "filtered");
XLabel("seconds"); Legend("lower right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$y = F^{-1}\,\mathrm{diag}(H)\,F x \tag{1}$$

Change to the basis of waves, multiply each coordinate by its **response** $H$, change back.

## Compute

```ndsharp
Console.WriteLine($"tones at {low} Hz and {high} Hz");
Sound(x, rate);
Sound(y, rate);
```

```text
tones at 109.375 Hz and 1000 Hz
```

[Listen (WAV)](lesson.cs_images/cell-004-1.wav)

[Listen (WAV)](lesson.cs_images/cell-004-2.wav)

## Check

```ndsharp
var pure = time.Map(t => Sin(2 * PI * low * t));
Check(y.Map(pure, (a, b) => Abs(a - b)).Max() < 1e-9, "only the low tone is left");
Console.WriteLine("high tone removed");
```

```text
high tone removed
```

### Answer

Transform, set the unwanted coefficients to zero, transform back.

## Limits

A sharp cut rings when the signal is not periodic in the block; real filters have smooth responses and run sample by sample.

## Exercises

1. The response of "do nothing"?
2. Is filtering linear?

### Solutions

1. All ones.
2. Yes.

## Summary

- A filter is a matrix that Fourier makes diagonal.
