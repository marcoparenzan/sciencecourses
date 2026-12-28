# 26.10 Chemistry

**Question.** How many molecules of each kind balance the burning of propane?

**You need:** 7.2, 7.3.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Balance a reaction | atoms × substances | null space (7.3) |
| Independent reactions in a mixture | stoichiometric matrix | rank (6.4) |
| Reaction rates | rate matrix | exponential (15.6) |
| Molecular orbitals | Hamiltonian matrix | eigenvalues (13.2) |
| Molecular vibrations | stiffness and mass | normal modes (16.9) |

## The picture

```ndsharp
var A = Matrix([3, 0, -1, 0], [8, 0, 0, -2], [0, 2, -2, -1]);   // rows C, H, O; columns C3H8, O2, CO2, H2O
var null_ = NullSpace(A);
var n = Column(null_, 0).Map(v => v / Column(null_, 0)[0]);
NewFigure(7, 4);
Bar([1, 2, 3, 4], n, color: Blue);
Text(0.8, 1.2, "C3H8"); Text(1.8, 5.2, "O2"); Text(2.8, 3.2, "CO2"); Text(3.8, 4.2, "H2O");
YLim(0, 6); Title("molecules in the balanced reaction");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$n_1\,\mathrm{C_3H_8} + n_2\,\mathrm{O_2} \to n_3\,\mathrm{CO_2} + n_4\,\mathrm{H_2O}$: atoms are conserved, one equation for each element.

$$An = 0 \tag{1}$$

## Compute

```ndsharp
Console.WriteLine("A =\n" + Show(A));
Console.WriteLine($"n = {Show(n, "0.##")}");
```

```text
A =
[ 3  0  -1   0 ]
[ 8  0   0  -2 ]
[ 0  2  -2  -1 ]
n = [1 5 3 4]
```

## Check

```ndsharp
Check(Multiply(A, n).All(v => Abs(v) < 1e-9), "atoms conserved");
Check(n.Map(new double[] { 1, 5, 3, 4 }, (a, b) => Abs(a - b)).Max() < 1e-9, "1, 5, 3, 4");
Console.WriteLine("C3H8 + 5 O2 -> 3 CO2 + 4 H2O");
```

```text
C3H8 + 5 O2 -> 3 CO2 + 4 H2O
```

### Answer

$\mathrm{C_3H_8} + 5\,\mathrm{O_2} \to 3\,\mathrm{CO_2} + 4\,\mathrm{H_2O}$.

## Limits

A null space of dimension 2 or more means that two independent reactions are mixed, and balancing alone does not fix the proportions.
