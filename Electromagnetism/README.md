# Electromagnetism, law by law

A course on the electric and magnetic fields: what each law says, a picture of it and a numerical check. The equations are implemented in the library `MathemaSharp.Electromagnetics`; the notebooks explain them and call it. [PLAN.md](PLAN.md) describes the course and how a lesson is built.

**State: 82 lessons** written and run in C# and PySharp; not reviewed by a person. Online at https://sciencecourses.marcoparenzan.it since 2027-01-02.

## Installation

The .NET 11 SDK, `jupytersharp` and two kernels:

| Notebook | Kernel | Version |
|---|---|---|
| `lesson.cs.ipynb` | `NDSharp.JupyterSharp.Kernel` | 0.1.0-net11-preview.14 or later |
| `lesson.py.ipynb` | `PySharp.JupyterSharp.Kernel` | 0.1.1-net11-preview.19 or later |

Both kernels carry `MathemaSharp.Electromagnetics`; PySharp also carries its `electromagnetics` module. Nothing else has to be installed.

## Run a lesson

```powershell
cd Lectures\01-fields-and-tools\01-fields
jupytersharp run lesson.cs.ipynb --in-place --markdown lesson.cs.md
jupytersharp run lesson.py.ipynb --in-place --markdown lesson.py.md
```

`lesson.*.md` and the `lesson.*_images` folders are generated: edit only the notebooks. The two notebooks of a lesson are not kept in step by anything: when a lesson changes, change both.

## Parts

| Part | Lessons |
|---|---|
| [1. Fields and tools](Lectures/01-fields-and-tools/README.md) | 8 |
| [2. Electrostatics](Lectures/02-electrostatics/README.md) | 8 |
| [3. Boundary value problems](Lectures/03-boundary-value-problems/README.md) | 7 |
| [4. Fields in matter](Lectures/04-matter/README.md) | 6 |
| [5. Magnetostatics](Lectures/05-magnetostatics/README.md) | 12 |
| [6. Induction](Lectures/06-induction/README.md) | 7 |
| [7. Maxwell's equations and energy](Lectures/07-maxwell-and-energy/README.md) | 9 |
| [8. Waves](Lectures/08-waves/README.md) | 9 |
| [9. Radiation](Lectures/09-radiation/README.md) | 6 |
| [10. Relativity](Lectures/10-relativity/README.md) | 10 |
