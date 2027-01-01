# Time series, one forecast at a time

A course on looking at series, forecasting them and judging the forecasts: every method is compared with a simpler one on data it has not seen. [PLAN.md](PLAN.md) describes the course and how a lesson is built.

**State: 108 lessons** written and run in C# and PySharp. Online at <https://sciencecourses.marcoparenzan.it/time-series>; not reviewed by a person.

| Part | Lessons |
|---|---|
| [1. Ideas and tools](Lectures/01-ideas-and-tools/README.md) | 13 |
| [2. Forecasting and judging a forecast](Lectures/02-forecasting-and-judging/README.md) | 9 |
| [3. Memory and autoregression](Lectures/03-memory-and-autoregression/README.md) | 9 |
| [4. Exponential smoothing](Lectures/04-exponential-smoothing/README.md) | 9 |
| [5. Decomposition](Lectures/05-decomposition/README.md) | 7 |
| [6. State space and the Kalman filter](Lectures/06-state-space/README.md) | 8 |
| [7. ARMA and ARIMA models](Lectures/07-arima/README.md) | 10 |
| [8. Changing variance and several series](Lectures/08-variance-and-several-series/README.md) | 10 |
| [9. Anomalies and outliers](Lectures/09-anomalies/README.md) | 12 |
| [10. Uncertainty and decisions](Lectures/10-uncertainty-and-decisions/README.md) | 8 |
| [11. The frequency domain](Lectures/11-frequency/README.md) | 7 |
| [12. Inputs and interventions](Lectures/12-inputs-and-interventions/README.md) | 6 |

## Installation

The .NET 11 SDK, `jupytersharp` and two kernels:

| Notebook | Kernel | Version |
|---|---|---|
| `lesson.cs.ipynb` | `NDSharp.JupyterSharp.Kernel` | 0.1.0-net11-preview.11 or later |
| `lesson.py.ipynb` | `PySharp.JupyterSharp.Kernel` | 0.1.1-net11-preview.15 or later |

The C# kernel preview.11 and `MathemaSharp.TimeSeries` preview.6 are in the local feed and on <https://nuget.marcoparenzan.com> (2027-01-02). To build the two kernels from source, from this folder:

```powershell
$k = 'D:\Dev\BuildArtifacts\TimeSeries\kernels'
dotnet publish ..\..\NDSharp\src\NDSharp.JupyterSharp.Kernel -c Release -o $k\ndsharp
dotnet publish ..\..\PySharp\src\PySharp.JupyterSharp.Kernel -c Release -p:PySharpExternalNatives=true -o $k\pysharp
$env:JUPYTERSHARP_KERNEL_PATHS = "$k\ndsharp;$k\pysharp"
cd Lectures\01-ideas-and-tools\01-what-is-a-time-series
jupytersharp run lesson.cs.ipynb --in-place --markdown lesson.cs.md
jupytersharp run lesson.py.ipynb --in-place --markdown lesson.py.md
```

Edit only the notebooks: `lesson.*.md` and `lesson.*_images` are generated. The data of a lesson are CSV files in its folder, all **simulated**; the recipes (with their seeds) are in [data](data), mostly [data/datasets.py](data/datasets.py): `python data\datasets.py <name> <folder>`.
