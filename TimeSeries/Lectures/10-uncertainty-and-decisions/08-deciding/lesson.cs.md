# 10.8 Deciding with a forecast: the cost of being wrong

**Question.** How many spare parts should be on the shelf tomorrow morning?

**You need:** 10.5, 10.6. **You get:** which quantile to act on.

## The idea

Not the forecast: the **quantile** that balances the two mistakes. If a missing unit costs $c_u$ and an unused one costs $c_o$, the expected cost is smallest when stocking $q$ with

$$P(\text{demand}\le q) = \frac{c_u}{c_u + c_o} \tag{1}$$

This is the **newsvendor** rule (Edgeworth, 1888; Arrow and others, 1951), and (1) is the pinball loss of 10.5 in money.

The forecast supplies the distribution; the business supplies the costs. The decision changes when the costs change, with the same forecast. This closes the circle of 1.9: why, what, how.

## The picture

Average daily cost of each stock level: a missing part costs 90, an unused one 10.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] y = Column<double>("demand.csv", 1);
double Cost(double q, double under, double over) => y.Average(d => under * Math.Max(0, d - q) + over * Math.Max(0, q - d));
double[] levels = Arange(9);
NewFigure(9, 4.2); Bar(levels, levels.Map(q => Cost(q, 90, 10)), color: Blue, width: 0.6); XLabel("units in stock"); YLabel("average cost per day"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

Three cost structures. Money in `Decimal128`.

```ndsharp
static void Decide(string under, string over)
{
    Decimal128 cu = Decimal128.Parse(under, CultureInfo.InvariantCulture), co = Decimal128.Parse(over, CultureInfo.InvariantCulture);
    Decimal128[] demand = Column<Decimal128>("demand.csv", 1);
    Decimal128 Total(int q)
    {
        Decimal128 s = Decimal128.Zero, stock = Decimal128.CreateChecked(q);
        foreach (var d in demand) s += d > stock ? cu * (d - stock) : co * (stock - d);
        return s;
    }
    int best = Enumerable.Range(0, 15).MinBy(Total);
    Console.WriteLine($"missing {under,3}, unused {over,3}: service level {double.CreateChecked(cu / (cu + co)):P0}, stock {best}, cost over 200 days {Total(best)}");
}
Decide("90", "10"); Decide("10", "10"); Decide("10", "40");
```

```text
missing  90, unused  10: service level 90 %, stock 3, cost over 200 days 4200.0000
missing  10, unused  10: service level 50 %, stock 2, cost over 200 days 1940.0000
missing  10, unused  40: service level 20 %, stock 0, cost over 200 days 3200.0000
```

## Check

The search agrees with the quantile rule (1): the smallest stock whose share of days covered reaches the ratio.

```ndsharp
foreach (var (under, over) in new[] { (90.0, 10.0), (10.0, 10.0), (10.0, 40.0) })
{
    int rule = Enumerable.Range(0, 15).First(q => y.Count(d => d <= q) / 200.0 >= under / (under + over));
    int search = Enumerable.Range(0, 15).MinBy(q => Cost(q, under, over));
    Console.WriteLine($"ratio {under / (under + over):0.0}: rule {rule}, search {search}");
    Check(Math.Abs(Cost(rule, under, over) - Cost(search, under, over)) < 1e-9, "same cost");
}
```

```text
ratio 0.9: rule 3, search 3
ratio 0.5: rule 2, search 2
ratio 0.2: rule 0, search 0
```

### Answer

It depends on the costs, not only on the forecast. When a missing part costs nine times an unused one, stock 3 (the 90 % quantile); with equal costs, 2; when unused parts are the expensive mistake, none. The search over costs and the quantile rule agree.

## Limits

One day at a time, no delivery delay, no carry-over: real stock control adds all three. The costs are often the least known numbers in the calculation, and the most important.

## Exercises

1. Which stock if both costs are equal?
2. What changes if unused parts can be sold the next day?

### Solutions

1. The median.
2. The cost of an unused part falls, so the stock goes up.

## Summary

- Act on a quantile, chosen by the costs.
- The forecast is a means to a decision.
