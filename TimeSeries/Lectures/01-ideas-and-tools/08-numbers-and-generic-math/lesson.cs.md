# 1.8 The numbers that carry a series

**Question.** The same data and the same formula: can the type of the numbers change the answer?

**You need:** 1.1. **You get:** binary and decimal floating point, and generic math.

## The idea

A computer keeps a fixed number of digits. In **binary** floating point (`Half`, `float`, `double`) the digits are bits, and 0.1 has no exact form. In **decimal** floating point (`Decimal32`, `Decimal64`, `Decimal128`, all three of IEEE 754) the digits are decimal, so 0.1 is exact.

| Type | Bytes | About how many decimal digits | Largest value |
|---|---|---|---|
| `Half` | 2 | 3 | 65 504 |
| `float` | 4 | 7 | $3.4\cdot10^{38}$ |
| `double` | 8 | 16 | $1.8\cdot10^{308}$ |
| `Decimal32` | 4 | 7 | $10^{97}$ |
| `Decimal64` | 8 | 16 | $10^{385}$ |
| `Decimal128` | 16 | 34 | $10^{6145}$ |

**Generic math.** In .NET a method can be written once for *any* of them:

```csharp
static T Mean<T>(T[] v) where T : IFloatingPointIeee754<T>
```

The constraint promises arithmetic, `T.Zero`, `T.Sqrt`, `T.Parse` and `T.CreateChecked`. The compiler builds a version for each type used. The whole `MathemaSharp.TimeSeries` library is written this way.

Decimal is not "more precise" than binary at the same size. It is **exact for numbers written in decimal**, which is what money and many instruments produce.

## The picture

Four values near a level $L$: $L+0.1,\ L+0.2,\ L+0.3,\ L+0.4$. Their shape does not depend on $L$: the mean is $L+0.25$ and $\rho_1 = 0.25$, exactly.

## Compute

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.Runtime.CompilerServices;

// The values are parsed from text, straight into T: no passage through double.
static T[] Values<T>(string level) where T : IFloatingPointIeee754<T> =>
    Enumerable.Range(1, 4).Select(i => T.Parse($"{level}.{i}", CultureInfo.InvariantCulture)).ToArray();

static void Probe<T>(string level) where T : IFloatingPointIeee754<T>
{
    T[] v = Values<T>(level);
    T mean = SeriesStatistics.Mean<T>(v);
    string rho;
    try { rho = double.CreateChecked(SeriesStatistics.Acf<T>(v, 1)[1]).ToString("0.0000"); }
    catch (ArgumentException) { rho = "none: the series is constant"; }
    Console.WriteLine($"{typeof(T).Name,-11} {Unsafe.SizeOf<T>(),2} bytes   mean {mean,-36} rho1 {rho}");
}
static void All(string level)
{
    Console.WriteLine($"level {level}");
    Probe<Half>(level); Probe<float>(level); Probe<double>(level);
    Probe<Decimal32>(level); Probe<Decimal64>(level); Probe<Decimal128>(level);
}
All("0"); All("1000000");
```

```text
level 0
Half         2 bytes   mean 0.2499                               rho1 0.2502
Single       4 bytes   mean 0.25                                 rho1 0.2500
Double       8 bytes   mean 0.25                                 rho1 0.2500
Decimal32    4 bytes   mean 0.25                                 rho1 0.2500
Decimal64    8 bytes   mean 0.25                                 rho1 0.2500
Decimal128  16 bytes   mean 0.25                                 rho1 0.2500
level 1000000
Half         2 bytes   mean Infinity                             rho1 NaN
Single       4 bytes   mean 1000000.25                           rho1 0.3000
Double       8 bytes   mean 1000000.2499999999                   rho1 0.2500
Decimal32    4 bytes   mean 1000000                              rho1 none: the series is constant
Decimal64    8 bytes   mean 1000000.25                           rho1 0.2500
Decimal128  16 bytes   mean 1000000.25                           rho1 0.2500
```

The famous sum, and the difference between **reading** a decimal number and **converting** one that was already binary.

```ndsharp
static void Sum<T>() where T : IFloatingPointIeee754<T>
{
    T a = T.Parse("0.1", CultureInfo.InvariantCulture), b = T.Parse("0.2", CultureInfo.InvariantCulture), c = T.Parse("0.3", CultureInfo.InvariantCulture);
    Console.WriteLine($"{typeof(T).Name,-11} 0.1 + 0.2 = {a + b,-22} equal to 0.3: {a + b == c}");
}
Sum<double>(); Sum<Decimal32>(); Sum<Decimal64>();
Console.WriteLine($"Decimal128 read from text:       {Decimal128.Parse("0.1", CultureInfo.InvariantCulture)}");
Console.WriteLine($"Decimal128 converted from double: {Decimal128.CreateChecked(0.1)}");
```

```text
Double      0.1 + 0.2 = 0.30000000000000004    equal to 0.3: False
Decimal32   0.1 + 0.2 = 0.3                    equal to 0.3: True
Decimal64   0.1 + 0.2 = 0.3                    equal to 0.3: True
Decimal128 read from text:       0.1
Decimal128 converted from double: 0.1000000000000000055511151231257827
```

## Check

Subtract the level first, and even `float` recovers $\rho_1 = 0.25$, provided the subtraction is done before the digits are lost.

```ndsharp
static double Centred<T>(string level) where T : IFloatingPointIeee754<T>
{
    // Read the exact text in a wide type, remove the level, and only then narrow to T.
    var wide = Values<Decimal128>(level);
    var origin = Decimal128.Parse(level, CultureInfo.InvariantCulture);
    T[] v = wide.Select(x => T.CreateChecked(x - origin)).ToArray();
    return double.CreateChecked(SeriesStatistics.Acf<T>(v, 1)[1]);
}
Console.WriteLine($"float {Centred<float>("1000000"):0.0000}, Decimal32 {Centred<Decimal32>("1000000"):0.0000}");
Check(Abs(Centred<float>("1000000") - 0.25) < 1e-6 && Abs(Centred<Decimal32>("1000000") - 0.25) < 1e-6, "centring first saves the answer");
```

```text
float 0.2500, Decimal32 0.2500
```

### Answer

Yes, when the level is large compared with the movements.

- `Half` overflows: the sum of the values is beyond 65 504.
- `float` does not fail and is wrong: 0.3000 instead of 0.25.
- `Decimal32`, with its 7 digits, reads all four values as 1000000. The series is constant and has no autocorrelation: the library says so with an exception.
- `double`, `Decimal64` and `Decimal128` get 0.25. The mean in `double` shows the binary rounding: 1000000.2499999999.

And `Decimal128.CreateChecked(0.1)` gives 0.1000000000000000055…: a number that has been through `double` does not become exact again. Read it from text.

## Limits

Decimal arithmetic is done in software on common processors and is much slower than `double`. Decimal does not make $1/3$ or a square root exact. Use it where the input is decimal and must stay so; for statistics on measured signals `double` is the usual choice.

## Exercises

1. Which types can hold the level 100 000?
2. Why does `float` give $\rho_1$ other than 0.25 at level 1 000 000, although it does not fail?

### Solutions

1. All but the 16-bit one, whose largest value is 65 504. Whether the small differences survive is another matter: with 7 digits, 100000.1 keeps one decimal.
2. Near a million, neighbouring `float` values are 0.0625 apart. The four inputs are rounded to that grid, so the formula works on other data.

## Summary

- The type fixes how many digits survive, and in which base.
- Remove a large level before narrowing.
- With generic math the method is written once and the type is a choice of the caller.
