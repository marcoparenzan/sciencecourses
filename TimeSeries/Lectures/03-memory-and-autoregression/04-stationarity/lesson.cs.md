# 3.4 Stationarity

**Question.** Will the level and the spread seen in the past still hold tomorrow?

**You need:** 1.4, 3.2. **You get:** two tests that start from opposite hypotheses.

## The idea

Most models in this part assume **stationarity**: mean, variance and autocorrelations do not change with time. Without it there is no "the" mean to estimate.

Two classical tests, which ask the question from opposite sides:

- **ADF** (augmented Dickey-Fuller). Regress the change on the previous level:
$$\nabla y_t = c + \rho\, y_{t-1} + \sum_{i=1}^{k}\delta_i \nabla y_{t-i} + e_t \tag{1}$$
 Null hypothesis: $\rho = 0$, a **unit root** (a walk). A very negative $t$-statistic rejects it. Under the null it does **not** follow the usual Student table: the 5 % value is $-2.86$.
- **KPSS**. Null hypothesis: **stationary**. It measures how far the partial sums of $y-\bar y$ wander. Large values reject; the 5 % value is 0.463.

Read them together. ADF rejects and KPSS does not: stationary. The opposite: difference. Both or neither: the data cannot say, or the truth is something else, such as a trend or a break.

## The picture

Four **simulated** series.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

var series = new[] { "noise", "ar2", "walk", "driftwalk" };
NewFigure(9, 7);
for (int i = 0; i < 4; i++)
{
    double[] v = Column<double>(series[i] + ".csv", 1);
    Subplot(4, 1, i + 1); Plot(Arange(v.Length), v, Blue, 0.8); Title(series[i]);
}
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
static void Both<T>(string name) where T : IFloatingPointIeee754<T>
{
    T[] v = Column<T>(name + ".csv", 1);
    var adf = Stationarity.Adf<T>(v, 4);
    var kpss = Stationarity.Kpss<T>(v, 5);
    Console.WriteLine($"{name,-10} {typeof(T).Name,-9} ADF {double.CreateChecked(adf.Statistic),7:0.00} ({(adf.Statistic < adf.Critical5 ? "rejects the walk" : "keeps the walk")})" +
        $"   KPSS {double.CreateChecked(kpss.Statistic),5:0.00} ({(kpss.Statistic > kpss.Critical5 ? "rejects stationarity" : "keeps stationarity")})");
}
foreach (var name in series) Both<double>(name);
Both<Decimal64>("walk");
```

```text
noise      Double    ADF   -8.98 (rejects the walk)   KPSS  0.24 (keeps stationarity)
ar2        Double    ADF   -9.42 (rejects the walk)   KPSS  0.06 (keeps stationarity)
walk       Double    ADF   -0.97 (keeps the walk)   KPSS  3.17 (rejects stationarity)
driftwalk  Double    ADF   -0.96 (keeps the walk)   KPSS  8.02 (rejects stationarity)
walk       Decimal64 ADF   -0.97 (keeps the walk)   KPSS  3.17 (rejects stationarity)
```

## Check

After one difference the walk must look stationary to both.

```ndsharp
double[] d = SeriesStatistics.Difference<double>(Column<double>("walk.csv", 1), 1);
var (a, k) = (Stationarity.Adf<double>(d, 4), Stationarity.Kpss<double>(d, 5));
Console.WriteLine($"differenced walk: ADF {a.Statistic:0.00}, KPSS {k.Statistic:0.00}");
Check(a.Statistic < a.Critical5 && k.Statistic < k.Critical5, "stationary");
```

```text
differenced walk: ADF -9.89, KPSS 0.11
```

### Answer

The tests give evidence, not a promise. Noise and AR are judged stationary by both; the two walks are judged not stationary by both (ADF $-0.97$, KPSS 3.17 for the walk). One difference turns the walk into a series both accept.

## Limits

Both tests are weak with short series and with memory close to a unit root: 0.98 and 1 look alike. A sudden change of level can mimic a walk.

## Exercises

1. A series with a straight-line trend plus noise: what does differencing do to the noise?
2. Why is it dangerous to rely on one test only?

### Solutions

1. $e_t - e_{t-1}$: the trend becomes a constant, and the noise doubles its variance and gains $r_1=-0.5$.
2. Each one, alone, cannot tell "no evidence against" from "true".

## Summary

- ADF assumes a walk, KPSS assumes stationarity.
- Agreeing tests say something; disagreeing ones say "look closer".
