# 26.9 Error-correcting codes and ciphers

**Question.** One bit of a 7-bit word arrives wrong. Which one?

**You need:** 7.2, 6.5.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Detect and correct errors | parity-check matrix over 0 and 1 | null space (7.2) |
| QR codes, discs, space probes | matrices over finite fields | elimination (5.1) |
| Classical matrix ciphers | invertible matrix modulo 26 | inverse (5.5) |
| Sharing a secret among several people | Vandermonde matrix | solve (5.3) |

## The picture

```ndsharp
var H = Matrix([0, 0, 0, 1, 1, 1, 1], [0, 1, 1, 0, 0, 1, 1], [1, 0, 1, 0, 1, 0, 1]);
NewFigure(7, 3.5);
Image(Arange(3).Map(i => Row(H, (int)i)), 0.5, 7.5, 0, 3, topFirst: true);
Title("column j is the number j written in binary");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

Arithmetic with $1 + 1 = 0$. A valid word satisfies $Hc = 0$. If bit $j$ flips, the received word is $r = c + e_j$ and

$$Hr = He_j = \text{column } j \text{ of } H \tag{1}$$

which spells $j$.

## Compute

```ndsharp
double[] sent = [0, 1, 1, 0, 0, 1, 1];
var received = (double[])sent.Clone(); received[4] = 1 - received[4];
var syndrome = Multiply(H, received).Map(v => v % 2);
int position = (int)(4 * syndrome[0] + 2 * syndrome[1] + syndrome[2]);
Console.WriteLine($"syndrome {Show(syndrome, "0")}: bit {position} is wrong");
```

```text
syndrome [1 0 1]: bit 5 is wrong
```

## Check

```ndsharp
Check(Multiply(H, sent).All(v => v % 2 == 0), "a valid word");
Check(position == 5, "bit 5");
received[position - 1] = 1 - received[position - 1];
Check(received.SequenceEqual(sent), "corrected");
Console.WriteLine("corrected");
```

```text
corrected
```

### Answer

The fifth: the syndrome is 101, five in binary.

## Limits

This code corrects one error in seven bits; two errors are corrected wrongly.
