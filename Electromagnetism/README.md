# Electromagnetism, law by law

A course on the electric and magnetic fields: what each law says, a picture of it and a numerical check. [PLAN.md](PLAN.md) describes the course and how a lesson is built.

**State: 30 lessons** written and run in C# and PySharp; not reviewed by a person. Online at <https://sciencecourses.marcoparenzan.it/electromagnetism>.

## Installation

The .NET 11 SDK, `jupytersharp` and two kernels:

| Notebook | Kernel | Version |
|---|---|---|
| `lesson.cs.ipynb` | `NDSharp.JupyterSharp.Kernel` | 0.1.0-net11-preview.11 or later |
| `lesson.py.ipynb` | `PySharp.JupyterSharp.Kernel` | 0.1.1-net11-preview.15 or later |

The course needs no other library: the vector calculus is written in the lessons.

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
| [1. Fields and tools](Lectures/01-fields-and-tools/README.md) | 6 |
| [2. Static fields](Lectures/02-static-fields/README.md) | 8 |
| [3. Changing fields](Lectures/03-changing-fields/README.md) | 6 |
| [4. Matter and energy](Lectures/04-matter-and-energy/README.md) | 6 |
| [5. Waves and circuits](Lectures/05-waves-and-circuits/README.md) | 4 |
