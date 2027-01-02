# ScienceSharp Courses · web application

Installation: the .NET 11 SDK is enough to read the courses. **Run all** also needs `jupytersharp` 0.3.1-net11-preview.10 or later and the kernels of the [course list](../README.md#installation): MatSharp kernel 0.1.0-net11-preview.17 or later (the first with `atand` and `besselj`, used by electronics 9.8 and 21.10; built from source until it is packed), PySharp kernel 0.1.1-net11-preview.14, NDSharp kernel 0.1.0-net11-preview.4 for electronics 0.1.0-net11-preview.9 for linear algebra 0.1.0-net11-preview.11 for time series; electromagnetism needs NDSharp kernel 0.1.0-net11-preview.14 and PySharp kernel 0.1.1-net11-preview.19.

From the repository root:

```powershell
dotnet run --project src/Courses.Web
dotnet test src/Courses.slnx
```

Open [the local site](http://localhost:5019).

## Courses

One application serves every course. A folder of the repository is a course when it has a `Lectures` folder with numbered parts and, inside them, numbered lesson folders with at least one `lesson.{m,py,cs}.ipynb`. The folder name gives the address (`LinearAlgebra` is `/linear-algebra`). Part titles come from each part's README. Restart the app after adding or moving lessons.

An optional `course.json` next to `Lectures` says how the course is presented: `title`, `heading` and `highlight` (the two halves of the big title), `summary`, `order` on the home page, and `figure` (`lesson`, `file` in that lesson's images, `alt`, `caption`).

| Address | What |
|---|---|
| `/` | the courses |
| `/{course}` | syllabus |
| `/{course}/lessons/{id}` | a lesson; `?view=notebook`, `?lang=py` or `cs` |
| `/{course}/labs` | labs, for the courses that have them |

The addresses of the time when the site held only electronics (`/lessons/{id}`, `/labs`, `/notebooks/{id}`) redirect to `/electronics/...`.

To read the courses from another folder, give the folder that holds the course folders:

```powershell
$env:Course__ContentRoot = 'D:\path\to\Courses'
dotnet run --project src/Courses.Web
```

The lesson reader uses the saved `lesson.*.md` export, with a fallback to the notebook view when the export is absent. Keep `lesson.*.ipynb`, `lesson.*.md`, and `lesson.*_images` together. MathJax loads from jsDelivr to display TeX.

The local launch profile enables **Run all** for the notebooks in the catalog. The app copies the selected notebook, and the data files next to it, to a temporary directory, runs JupyterSharp on the copy, and puts the fresh outputs into the cells, with the time of the run. The saved course files remain intact. **Clear outputs** empties the cells on the page, so that it is visible that what appears next has just been computed; **Saved outputs** brings the published ones back. If `jupytersharp` is missing from the server's PATH, set `Course__JupyterSharp` to its executable path. Set `Course__KernelPaths` to the plugin folders (several, separated by `;`) when the kernels are not in the standard JupyterSharp folders: the list replaces the other discovery, so name every kernel you need. The app otherwise checks the standard Windows installation of the kernel of the lesson, then uses JupyterSharp's normal kernel discovery.

Execution defaults to disabled when the local launch profile is absent. A server with it enabled lets every visitor start a run. The temporary directory separates files for each run. JupyterSharp still executes under the server's account.

Lesson 2.3 includes an original theory note and a live RC lab. The lab evaluates the ideal charging equation directly in Blazor. The notebook runs the published exercise through MatSharp.

## MatSharp, PySharp and C#

A switch next to the lesson tabs shows the lesson and its notebook in the languages that lesson has. A lesson opens in the `language` of its course.json (`cs` for linear algebra), else in MatSharp when it has it, else PySharp, else C#; the `lang` query parameter chooses another, and the sidebar, the previous and next links and the links between lessons keep it. A language is added to a course by adding the files: `lesson.py.ipynb`, `lesson.py.md` and `lesson.py_images` in the same folder.

Running a PySharp notebook needs the PySharp kernel (`PySharp.JupyterSharp.Kernel` 0.1.1-net11-preview.14 or later): the app looks in the standard JupyterSharp `kernels\pysharp` folder, or set `Course__KernelPaths` to the folder of the plugin (it can list several folders, separated by `;`).

A run is stopped after 300 seconds; `Course__TimeoutSeconds` changes the limit.

## Editing the stylesheet

Tailwind CSS 4 scans the Razor components and compiles `wwwroot/app.css` from `tailwind.css`. The generated CSS is included in Git, so running or publishing the .NET app requires no Node.js. From `src/Courses.Web`, install the pinned packages with `npm ci`, then use `npm run build:css` before committing a style change. Use `npm run watch:css` while editing.

## Labs

Some lessons have a **Lab** tab: sliders that redraw charts as they move, listed at `/labs`. The site computes them itself (`Courses.Web/Labs`), with no notebook and no kernel, so they also work where **Run all** is off. To add one, add a `Lab` to `LabCatalog`: the course (`Course`, electronics when not given) and the lesson it belongs to, its sliders and a function that returns charts, values and, if wanted, sounds. `LabTests` computes every lab at the ends of its sliders.

## Published site

The site is at <https://electronics-course.marcoparenzan.it> (custom domain since 2026-12-25, with an App Service managed certificate bound by SNI; <https://electronics-marcoparenzan.azurewebsites.net> still works). Azure App Service `electronics-marcoparenzan`, resource group and plan `marcoparenzan`, subscription "Azure subscription 1", Windows, .NET 11, WebSockets on. **Run all** is on there: any visitor can run the notebooks of the courses (not code of their own), one at a time, on the CPU of the plan. The deployed site carries its own JupyterSharp with the MatSharp, PySharp and C# kernels in the `jupytersharp` folder, set with the app settings `Course__EnableExecution=true` and `Course__JupyterSharp=jupytersharp\JupyterSharp.Cli.exe`. Set `Course__EnableExecution=false` to turn it off.

**Two sites.** The address above still serves the earlier application, with only electronics. This application, with all the courses, is at <https://sciencecourses.marcoparenzan.it> (since 2026-12-29; also <https://sciencecourses-marcoparenzan.azurewebsites.net>): App Service `sciencecourses-marcoparenzan`, same resource group, plan, subscription and settings as above, except `Course__ContentRoot=Content`. The custom domain has a CNAME and an `asuid` TXT record in the DNS of `marcoparenzan.it` (at Netsons) and an App Service managed certificate bound by SNI through the REST API.

It is deployed by hand; there is no pipeline. The source is public: <https://github.com/marcoparenzan/sciencecourses>, linked from the site header (**Source**). To publish a new version, from the repository root:

```powershell
$out = 'D:\Dev\BuildArtifacts\tmp\courses-publish-<date>'
dotnet publish src/Courses.Web -c Release -o $out
foreach ($course in 'Electronics', 'LinearAlgebra', 'TimeSeries', 'Electromagnetism') {
    New-Item -ItemType Directory -Force "$out\Content\$course" | Out-Null
    Copy-Item "$course\Lectures", "$course\course.json" "$out\Content\$course" -Recurse
}
python src/bundle-jupytersharp.py D:\Dev\Science D:\Dev\BuildArtifacts\tmp\jupytersharp-<date> "$out\jupytersharp"
# zip the folder, stop the app (see below), then upload the zip to Kudu (az webapp deploy dropped the connection; zipdeploy with a bearer token worked)
curl -X POST -H "Authorization: Bearer $(az account get-access-token --subscription 'Azure subscription 1' --query accessToken -o tsv)" -H "Content-Type: application/zip" --data-binary @courses.zip "https://sciencecourses-marcoparenzan.scm.azurewebsites.net/api/zipdeploy?isAsync=true"
```

**Stop the app while the files are copied** (`az webapp stop`, then `az webapp start` when `/api/deployments/latest` reports status 4; `-g marcoparenzan -n sciencecourses-marcoparenzan`). On 2027-01-02 a deploy to the running site restarted the application during the copy: it found a lesson file still open, failed at startup and answered 500.30 until it was restarted by hand. The site is unreachable while stopped; not yet tried with this order.

Build the JupyterSharp bundle once after a change in the suite and reuse it for the deploys that follow (copy its folder into the publish output as `jupytersharp`); the folders given to the script must not exist yet. Before publishing, re-run the lessons with the new bundle and compare the outputs, so that the saved pages match what **Run all** gives. When testing a bundle on this machine, clear `JUPYTERSHARP_KERNEL_PATHS`: it would replace the bundled one.
