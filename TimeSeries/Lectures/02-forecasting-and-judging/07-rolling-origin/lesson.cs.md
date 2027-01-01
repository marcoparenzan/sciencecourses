# 2.7 Testing on days the model has not seen

**Question.** Which of four simple methods forecasts the next two weeks of a building's energy use best, and how much can one test period mislead?

**You need:** 1.7, 1.8, and 2.1 to 2.6. **You get:** the rolling-origin backtest, used from here on to compare methods.

## The picture

The data are **simulated**: 104 weeks of daily energy use of a building, starting on a Monday. There is a weekly pattern, a yearly wave, a slow rise and correlated noise. The file is `daily_energy.csv`.

```ndsharp
using MathemaSharp.TimeSeries;
using System.IO;

double[] y = File.ReadLines("daily_energy.csv").Skip(1).Select(line => double.Parse(line.Split(',')[1])).ToArray();
double[] day = Arange(y.Length);
NewFigure(9, 6);
Subplot(2, 1, 1); Plot(day, y, Gray, 1); YLabel("kWh per day"); Title("two years");
Subplot(2, 1, 2); Plot(day[^56..], y[^56..], Gray, style: "o-", markerSize: 4); XLabel("day"); YLabel("kWh per day"); Title("last eight weeks");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-003-1.png)

## Equations

At the **origin** $T$ a method sees $y_1,\dots,y_T$ and nothing else. It forecasts the next $H$ days. With season length $m=7$ and $h = 1,\dots,H$:

$$\text{mean: } \hat y_{T+h} = \frac1T\sum_{t=1}^{T} y_t, \qquad \text{naive: } \hat y_{T+h} = y_T, \qquad \text{drift: } \hat y_{T+h} = y_T + h\,\frac{y_T-y_1}{T-1} \tag{1}$$

$$\text{seasonal naive: } \hat y_{T+h} = y_{T+h-m\lceil h/m\rceil} \tag{2}$$

The error of one origin is the mean absolute error over the horizon:

$$\mathrm{MAE}(T) = \frac1H\sum_{h=1}^{H}\left|y_{T+h}-\hat y_{T+h}\right| \tag{3}$$

A **rolling origin** repeats the experiment at $T = T_0,\ T_0+s,\ T_0+2s,\dots$, as long as $T+H\le n$, and averages over the $K$ origins:

$$K = \left\lfloor\frac{n-H-T_0}{s}\right\rfloor+1, \qquad \overline{\mathrm{MAE}} = \frac1K\sum_{k=0}^{K-1}\mathrm{MAE}(T_0+ks) \tag{4}$$

Here $n=728$, the first training set is one year ($T_0=364$), the horizon is two weeks ($H=14$) and the origin moves by two weeks ($s=14$).

## Compute

First the usual shortcut: keep the last two weeks aside, and measure once.

```ndsharp
string[] names = ["mean", "naive", "drift", "seasonal naive"];
Func<double[], int, double[]>[] methods =
[
    (past, h) => ReferenceForecasts.Mean<double>(past, h),
    (past, h) => ReferenceForecasts.Naive<double>(past, h),
    (past, h) => ReferenceForecasts.Drift<double>(past, h),
    (past, h) => ReferenceForecasts.SeasonalNaive<double>(past, 7, h),
];
string[] colors = [Green, Orange, "#8250c4", Blue];

const int H = 14, T0 = 364;
int last = y.Length - H;
NewFigure(9, 4.5);
Plot(day[^42..], y[^42..], Gray, style: "o-", markerSize: 4, label: "data");
for (int i = 0; i < methods.Length; i++)
{
    double[] forecast = methods[i](y[..last], H);
    Plot(day[last..], forecast, colors[i], 2, label: names[i]);
    Console.WriteLine($"{names[i],-15} MAE on the last {H} days: {Accuracy.Mae<double>(y[last..], forecast),6:0.0} kWh");
}
XLabel("day"); YLabel("kWh per day"); Legend("lower left");
ShowFigure();
```

```text
mean            MAE on the last 14 days:   94.0 kWh
naive           MAE on the last 14 days:  111.3 kWh
drift           MAE on the last 14 days:  112.1 kWh
seasonal naive  MAE on the last 14 days:   23.3 kWh
```

![Figure 2](lesson.cs_images/cell-006-1.png)

That is one experiment. Another fortnight might have given another answer. Now the same test at every origin of the second year, with each method redone on the past of that origin.

```ndsharp
var folds = methods.Select(method => RollingOrigin.Evaluate<double>(y, T0, H, method, step: H)).ToArray();
double[] origins = folds[0].Select(fold => (double)fold.Origin).ToArray();
NewFigure(9, 4.5);
Console.WriteLine($"{folds[0].Length} origins");
Console.WriteLine($"{"method",-15} {"mean MAE",9} {"best",7} {"worst",7} {"wins",5}");
for (int i = 0; i < methods.Length; i++)
{
    double[] errors = folds[i].Select(fold => fold.Mae).ToArray();
    int wins = Enumerable.Range(0, errors.Length).Count(k => errors[k] == folds.Min(f => f[k].Mae));
    Console.WriteLine($"{names[i],-15} {errors.Average(),9:0.0} {errors.Min(),7:0.0} {errors.Max(),7:0.0} {wins,5}");
    Plot(origins, errors, colors[i], 2, "o-", names[i], 4);
}
XLabel("origin T (day)"); YLabel("MAE over 14 days, kWh"); Legend("upper left");
ShowFigure();
```

```text
26 origins
method           mean MAE    best   worst  wins
mean                 67.3    44.6    94.0     0
naive               114.8    94.3   142.4     0
drift               116.9    95.9   144.0     0
seasonal naive       18.7     7.2    41.0    26
```

![Figure 3](lesson.cs_images/cell-008-1.png)

The same forecasts, averaged by how far ahead they look instead of by origin.

```ndsharp
double[] ahead = Arange(H).Map(h => h + 1);
NewFigure(9, 4.5);
for (int i = 0; i < methods.Length; i++)
{
    double[] byHorizon = Enumerable.Range(0, H).Select(h => folds[i].Average(fold => Math.Abs(fold.Actual[h] - fold.Forecast[h]))).ToArray();
    Plot(ahead, byHorizon, colors[i], 2, "o-", names[i], 4);
}
XLabel("days ahead h"); YLabel("mean absolute error, kWh"); Legend("upper left");
ShowFigure();
```

![Figure 4](lesson.cs_images/cell-010-1.png)

## Check

The number of origins must be the one of equation (4), and equation (2), written out index by index, must give the same errors as the run above.

```ndsharp
int K = (y.Length - H - T0) / H + 1;
double total = 0;
for (int k = 0; k < K; k++)
{
    int T = T0 + k * H;
    for (int h = 1; h <= H; h++)
        total += Math.Abs(y[T + h - 1] - y[T + h - 7 * ((h + 6) / 7) - 1]);   // arrays count from 0
}
double byHand = total / (K * H), fromRun = folds[3].Average(fold => fold.Mae);
Console.WriteLine($"origins: {K}, seasonal naive by hand {byHand:0.000}, from the backtest {fromRun:0.000}");
Check(K == folds[3].Length, "number of origins");
Check(Abs(byHand - fromRun) < 1e-9, "same error both ways");
```

```text
origins: 26, seasonal naive by hand 18.660, from the backtest 18.660
```

### Answer

**Seasonal naive**: its mean error is 18.7 kWh, and it is the best method at all 26 origins. A single test period gives the right winner here but a poor idea of the error: 23.3 kWh on the last fortnight, while the fortnights of the year range from 7.2 to 41.0. The mean method, on that same fortnight, shows its worst result of the year (94.0 against 67.3 on average).

### Read the last figure

Naive and drift are bad five days out of seven and good on days 6, 7, 13 and 14. The reason is in the design of the test: $T_0=364$ and $s=14$ are multiples of 7, so **every origin is a Monday** and $y_T$ is always a Sunday. The naive forecast is a Sunday value, right for weekends only. A step that is a multiple of the season tests one kind of starting day and no other.

## The same backtest in other numbers

The methods and the backtest of the library are generic: the number type is a parameter. Nothing is rewritten.

```ndsharp
static void Backtest<T>() where T : IFloatingPointIeee754<T>
{
    T[] series = File.ReadLines("daily_energy.csv").Skip(1)
        .Select(line => T.Parse(line.Split(',')[1], System.Globalization.CultureInfo.InvariantCulture)).ToArray();
    var folds = RollingOrigin.Evaluate<T>(series, 364, 14, (past, h) => ReferenceForecasts.SeasonalNaive<T>(past, 7, h), step: 14);
    T sum = folds.Aggregate(T.Zero, (total, fold) => total + fold.Mae);
    Console.WriteLine($"{typeof(T).Name,-11} seasonal naive, mean MAE {sum / T.CreateChecked(folds.Length)}");
}
Backtest<float>(); Backtest<double>(); Backtest<Decimal32>(); Backtest<Decimal64>(); Backtest<Decimal128>();
```

```text
Single      seasonal naive, mean MAE 18.659885
Double      seasonal naive, mean MAE 18.65989010989011
Decimal32   seasonal naive, mean MAE 18.65988
Decimal64   seasonal naive, mean MAE 18.65989010989012
Decimal128  seasonal naive, mean MAE 18.65989010989010989010989010989012
```

The digits differ from the type's own precision onwards (lesson 1.8), far below the 0.1 kWh to which the data were recorded: for this question any of these types will do.

## Limits

- The origins are not independent experiments: their training sets overlap almost entirely. The spread of the errors shows how much results vary; it is not a confidence interval.
- A backtest is only honest if **everything** is redone on the past of each origin: scaling, filling of missing values, choice of parameters. Here is what one leak does. The "method" below is a 7-day average centred on the day it forecasts, so it reads the future.

```ndsharp
double leak = Enumerable.Range(T0, K * H).Average(t => Math.Abs(y[t] - y[(t - 3)..Math.Min(t + 4, y.Length)].Average()));
double seasonLeak = Enumerable.Range(T0, K * H).Average(t => Math.Abs(y[t] - (y[t - 7] + y[Math.Min(t + 7, y.Length - 1)]) / 2));
Console.WriteLine($"centred 7-day average (reads the future):           MAE {leak:0.0} kWh");
Console.WriteLine($"average of last week and NEXT week (reads the future): MAE {seasonLeak:0.0} kWh");
```

```text
centred 7-day average (reads the future):           MAE 57.4 kWh
average of last week and NEXT week (reads the future): MAE 16.4 kWh
```

The second one looks excellent and cannot exist: on the day of the forecast, next week has not happened.

## Exercises

1. Move the origin by one day ($s=1$) instead of fourteen. How many origins are there, and does the ranking change?
2. Make the horizon one day ($H=1$, $s=1$). Which method gains the most, and why?

### Solutions

```ndsharp
foreach (var (horizon, step) in new[] { (14, 1), (1, 1) })
{
    var result = methods.Select(method => RollingOrigin.Evaluate<double>(y, T0, horizon, method, step)).ToArray();
    Console.WriteLine($"H = {horizon}, s = {step}: {result[0].Length} origins; " +
        string.Join(", ", result.Select((r, i) => $"{names[i]} {r.Average(fold => fold.Mae):0.0}")));
}
```

```text
H = 14, s = 1: 351 origins; mean 66.3, naive 69.0, drift 69.5, seasonal naive 18.6
H = 1, s = 1: 364 origins; mean 67.1, naive 48.2, drift 48.2, seasonal naive 18.0
```

1. $s=1$ gives 351 origins. The order stays the same (seasonal naive, mean, naive, drift), but the naive error falls from 114.8 to 69.0 kWh, close to the 66.3 of the mean: the origins now fall on every day of the week.
2. Naive and drift gain the most, from about 69 to 48 kWh: one day ahead, the last value is a good guess on most days, and bad only across the start and the end of a weekend. The mean and the seasonal naive hardly change, because their forecasts do not depend on how recent the last value is.

## Summary

- One test period is one experiment. Rolling the origin repeats it.
- At each origin the method sees the past only, including in its preprocessing.
- Report the average **and** the spread, and keep the simple method until another one beats it on the same origins.
