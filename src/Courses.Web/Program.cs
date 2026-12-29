using Courses.Web;
using Courses.Web.Components;

var builder = WebApplication.CreateBuilder(args);
builder.Services.AddRazorComponents().AddInteractiveServerComponents();
builder.Services.AddSingleton<CourseCatalog>();
builder.Services.AddSingleton<CourseMarkdown>();
builder.Services.AddSingleton<NotebookRun>();

var app = builder.Build();
var catalog = app.Services.GetRequiredService<CourseCatalog>();

if (!app.Environment.IsDevelopment())
    app.UseExceptionHandler("/Error", createScopeForErrors: true);

app.UseStatusCodePagesWithReExecute("/not-found", createScopeForStatusCodePages: true);
app.UseAntiforgery();

app.MapGet("/{course}/notebooks/{id}", (string course, string id, string? lang) =>
{
    if (catalog.Find(course, id)?.In(CourseLanguage.From(lang)) is not { } lesson)
        return Results.NotFound();
    var suffix = lesson.Language.Key switch { "py" => "-python", "cs" => "-csharp", _ => "" };
    return Results.File(lesson.Notebook, "application/x-ipynb+json", $"{course}-{id}{suffix}.ipynb");
});

app.MapGet("/media/{course}/{id}/{lang}/{name}", (string course, string id, string lang, string name, HttpContext context) =>
{
    if (CourseLanguage.From(lang) is not { } language ||
        catalog.Find(course, id) is not { } lesson || !lesson.Has(language) ||
        CourseCatalog.MediaType(name) is not { } type ||
        !System.Text.RegularExpressions.Regex.IsMatch(name, @"^[a-zA-Z0-9][a-zA-Z0-9_.-]*$"))
        return Results.NotFound();

    var path = Path.Combine(lesson.In(language).Images, name);
    if (!File.Exists(path))
        return Results.NotFound();
    context.Response.Headers.ContentSecurityPolicy = "default-src 'none'; style-src 'unsafe-inline'; sandbox";
    context.Response.Headers.XContentTypeOptions = "nosniff";
    return Results.File(path, type, enableRangeProcessing: true);
});

// The addresses of the time when the site held only the electronics course.
IResult Moved(string path, HttpContext context) =>
    Results.Redirect("/electronics" + path + context.Request.QueryString, permanent: true);

app.MapGet("/labs", (HttpContext context) => Moved("/labs", context));
app.MapGet("/lessons/{id}", (string id, HttpContext context) => Moved("/lessons/" + Uri.EscapeDataString(id), context));
app.MapGet("/notebooks/{id}", (string id, HttpContext context) => Moved("/notebooks/" + Uri.EscapeDataString(id), context));

app.MapStaticAssets();
app.MapRazorComponents<App>().AddInteractiveServerRenderMode();
app.Run();
