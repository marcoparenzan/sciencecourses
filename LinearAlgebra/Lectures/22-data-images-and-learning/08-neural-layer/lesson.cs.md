# 22.8 A neural network layer: a linear map and a bend

**Question.** Can a matrix separate the points of "exclusive or"?

**You need:** 3.1, 12.8. **You get:** why layers need a non-linearity.

## The picture

```ndsharp
var inputs = new[] { new double[] { 0, 0 }, [0, 1], [1, 0], [1, 1] };
double[] target = [0, 1, 1, 0];
var W = Matrix([1, 1], [1, 1]);
double[] bias = [0, -1];
double Relu(double v) => Max(0, v);
var hidden = inputs.Map(x => Multiply(W, x).Map(bias, (a, b) => Relu(a + b)));
NewFigure(10, 4.5);
Subplot(1, 2, 1);
for (int i = 0; i < 4; i++) Plot([inputs[i][0]], [inputs[i][1]], target[i] == 1 ? Orange : Blue, style: "o", markerSize: 14);
XLim(-0.5, 1.5); YLim(-0.5, 1.5); Title("inputs: not separable by a line");
Subplot(1, 2, 2);
for (int i = 0; i < 4; i++) Plot([hidden[i][0]], [hidden[i][1]], target[i] == 1 ? Orange : Blue, style: "o", markerSize: 14);
Plot([0, 2.5], [-0.25, 1], Gray, style: "--");
XLim(-0.5, 2.5); YLim(-0.5, 1.5); Title("after the layer: separable");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$h = \sigma(Wx + b), \qquad y = c^\mathsf{T}h \tag{1}$$

Without $\sigma$, two layers are one matrix: $W_2(W_1x) = (W_2W_1)x$. The bend folds the plane so that a later line can separate.

## Compute

```ndsharp
double[] c = [1, -2];
var output = hidden.Map(h => Dot(c, h));
Console.WriteLine($"outputs {Show(output, "0")}");
var A = Matrix([0, 0, 1], [0, 1, 1], [1, 0, 1], [1, 1, 1]);
var best = Solve(Multiply(Transpose(A), A), Multiply(Transpose(A), target));
Console.WriteLine($"best purely linear fit: {Show(Multiply(A, best), "0.##")}");
```

```text
outputs [0 1 1 0]
best purely linear fit: [0.5 0.5 0.5 0.5]
```

## Check

```ndsharp
Check(output.SequenceEqual(target), "exclusive or computed");
Check(Multiply(A, best).All(v => Abs(v - 0.5) < 1e-9), "a linear map can only say one half");
Console.WriteLine("one bend is enough here");
```

```text
one bend is enough here
```

### Answer

No: the best linear map answers 0.5 everywhere. With one layer and a bend, yes.

## Limits

Here the weights were chosen by hand; training finds them by gradient descent (22.7), with no guarantee of the best.

## Exercises

1. Two linear layers without $\sigma$: what are they?
2. Shape of $W$ from 784 inputs to 10 outputs?

### Solutions

1. One linear layer.
2. $10\times784$.

## Summary

- Networks are matrices with bends between them.
