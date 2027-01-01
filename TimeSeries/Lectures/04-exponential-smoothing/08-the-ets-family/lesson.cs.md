# 4.8 The ETS family and model choice

**Question.** Which of all these smoothing methods should a series get?

**You need:** 4.6, 2.6. **You get:** estimating the parameters and choosing the form.

## The idea

The methods form a family, named by **E**rror, **T**rend and **S**eason: none, additive, damped, multiplicative. Each member has parameters to estimate and states to start.

Two steps: estimate the parameters of each member by least one-step squared error; then compare members. A richer member always fits better, so charge for parameters. With $n$ errors and $k$ parameters, the **Akaike criterion** for normal errors is

$$\mathrm{AIC} = n \ln\!\left(\frac{\mathrm{SSE}}{n}\right) + 2k \tag{1}$$

Smaller is better. It is a relative number, comparable only between models of the **same data**: a model of $\log y$ is not comparable with one of $y$.

Several parameters are searched together with the **Nelder-Mead** simplex, which moves a triangle downhill using values only.

## The picture

Four members fitted to the **simulated** multiplicative series.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

static double Sse(double[] v, int kind, double[] p)
{
    if (p.Any(x => x < 0 || x > 1)) return double.PositiveInfinity;
    return kind switch
    {
        0 => ExponentialSmoothing.Ses<double>(v, p[0], 0).Sse,
        1 => ExponentialSmoothing.Holt<double>(v, p[0], p[1], 0).Sse,
        2 => ExponentialSmoothing.HoltWinters<double>(v, 12, p[0], p[1], p[2], 0).Sse,
        _ => MultiplicativeSmoothing.HoltWinters<double>(v, 12, p[0], p[1], p[2], 0).Sse,
    };
}
string[] names = ["level only", "trend", "additive season", "multiplicative season"];
int[] count = [1, 2, 3, 3];
// The simplex finds a local minimum: start it from three places and keep the best.
static double[] Parameters(double[] v, int kind, int k) =>
    new[] { 0.15, 0.5, 0.85 }.Select(start => Optimizer.NelderMead<double>(p => Sse(v, kind, p), Enumerable.Repeat(start, k).ToArray(), 0.1))
        .MinBy(p => Sse(v, kind, p))!;
double[] y = Column<double>("monthly.csv", 1);
double[] aic = Enumerable.Range(0, 4).Select(i => { var p = Parameters(y, i, count[i]); int n = y.Length - 12;
    return n * Math.Log(Sse(y, i, p) / n) + 2 * count[i]; }).ToArray();
NewFigure(9, 4.2); Bar(Arange(4), aic, 0.5, Blue); XLabel("0 level, 1 trend, 2 additive, 3 multiplicative"); YLabel("AIC"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

The same choice for the series with an additive season.

```ndsharp
foreach (var file in new[] { "monthly", "season" })
{
    double[] v = Column<double>(file + ".csv", 1);
    var scores = Enumerable.Range(0, 4).Select(i => { var p = Parameters(v, i, count[i]); int n = v.Length - 12;
        return (Name: names[i], Aic: n * Math.Log(Sse(v, i, p) / n) + 2 * count[i], P: p); }).ToArray();
    foreach (var s in scores) Console.WriteLine($"{file,-8} {s.Name,-22} AIC {s.Aic,7:0}   parameters {string.Join(" ", s.P.Select(x => x.ToString("0.00")))}");
    Console.WriteLine($"{file}: choose {scores.MinBy(s => s.Aic).Name}");
}
```

```text
monthly  level only             AIC     668   parameters 1.00
monthly  trend                  AIC     644   parameters 0.87 1.00
monthly  additive season        AIC     528   parameters 0.06 0.13 0.74
monthly  multiplicative season  AIC     467   parameters 0.05 0.20 0.20
monthly: choose multiplicative season
season   level only             AIC     607   parameters 1.00
season   trend                  AIC     595   parameters 0.84 1.00
season   additive season        AIC     333   parameters 0.06 0.04 0.21
season   multiplicative season  AIC     350   parameters 0.04 0.04 0.42
season: choose additive season
```

## Check

The choice must match how each series was built.

```ndsharp
static string Choose(double[] v, string[] names, int[] count) => names[Enumerable.Range(0, 4).MinBy(i => Sse(v, i, Parameters(v, i, count[i])) * Math.Exp(2.0 * count[i] / (v.Length - 12)))];
Check(Choose(Column<double>("monthly.csv", 1), names, count) == "multiplicative season", "monthly");
Check(Choose(Column<double>("season.csv", 1), names, count) == "additive season", "season");
Console.WriteLine("checked");
```

```text
checked
```

### Answer

The one with the smallest penalised error. The multiplicative series gets the multiplicative season (AIC 467 against 528 for the additive), the additive series the additive one (333 against 350): both as they were built.

## Limits

Only four members here, with fixed starting states and without counting them in $k$; full ETS software estimates the start too and offers multiplicative errors. The two searches (simplex in C#, grid in Python) can stop at slightly different parameters.

## Exercises

1. Why can AIC not compare a model of $y$ with a model of $\log y$?
2. With very short series, which is the risk of the richest member?

### Solutions

1. The errors are measured on different scales.
2. It has enough parameters to follow the noise.

## Summary

- Estimate each member, then compare with a penalty for parameters.
- AIC compares only models of the same data.
