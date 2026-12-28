# 26.2 Sound and music

**Question.** Which three notes are in this chord?

**You need:** 19.4, 19.7.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Which tones are present | Fourier matrix | change of basis (19.4) |
| Equalisers, noise removal | diagonal in the Fourier basis | filtering (19.7) |
| Echo and reverberation | circulant or Toeplitz matrix | convolution (19.6) |
| Audio compression | cosine basis | truncation (19.8) |
| Vibrating strings and drums | stiffness matrix | eigenvalues (13.10, 16.9) |

## The picture

```ndsharp
int rate = 8000, n = 8000;
var t = Arange(n).Map(k => k / rate);
var x = t.Map(s => Sin(2 * PI * 440 * s) + 0.8 * Sin(2 * PI * 550 * s) + 0.6 * Sin(2 * PI * 660 * s));
NewFigure(9, 3.5);
Plot(t[..400], x[..400], Blue); XLabel("seconds"); Title("the chord, 50 ms");
ShowFigure();
Sound(x, rate);
```

![Figure 1](lesson.cs_images/cell-002-1.png)

[Listen (WAV)](lesson.cs_images/cell-002-2.wav)

## Equations

The samples are coordinates in the standard basis. In the basis of waves,

$$X = Fx \tag{1}$$

a pure tone is a single pair of non-zero coordinates.

## Compute

```ndsharp
var size = Abs(Spectrum(x))[..(n / 2)];
var peaks = Find(size.Length, k => size[(int)k] > 1000);
foreach (var k in peaks) Console.WriteLine($"{k * (double)rate / n} Hz, amplitude {2 * size[k] / n:0.##}");
```

```text
440 Hz, amplitude 1
550 Hz, amplitude 0.8
660 Hz, amplitude 0.6
```

## Check

```ndsharp
Check(peaks.SequenceEqual(new[] { 440, 550, 660 }), "three notes");
Console.WriteLine("A, C sharp and E in just intonation (4 : 5 : 6)");
```

```text
A, C sharp and E in just intonation (4 : 5 : 6)
```

### Answer

440, 550 and 660 Hz: an A major chord in the ratios 4 : 5 : 6.

## Limits

Real notes have overtones, change in time and rarely fit a whole number of periods: one transforms short windows.
