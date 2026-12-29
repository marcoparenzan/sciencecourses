using System.Text.Json;
using System.Text.RegularExpressions;

namespace Courses.Web;

/// <summary>
/// A language the lessons are written in. The key is the second part of the file name (lesson.{key}.ipynb) and the
/// <c>lang</c> query parameter; the kernel is the JupyterSharp one that runs it.
/// </summary>
public sealed record CourseLanguage(string Key, string Label, string Kernel)
{
    public static CourseLanguage MatSharp { get; } = new("m", "MatSharp", "matsharp");
    public static CourseLanguage PySharp { get; } = new("py", "PySharp", "pysharp");
    public static CourseLanguage CSharp { get; } = new("cs", "C#", "ndsharp");

    /// <summary>In order of preference: the first one a lesson has is the one it opens in.</summary>
    public static IReadOnlyList<CourseLanguage> All { get; } = [MatSharp, PySharp, CSharp];

    /// <summary>The language of a <c>lang</c> query parameter; null when it is missing or unknown.</summary>
    public static CourseLanguage? From(string? key) => All.FirstOrDefault(language => language.Key == key);
}

public sealed record Lesson(string Course, string Id, string Title, string Folder, CourseLanguage DefaultLanguage)
{
    public CourseLanguage Language { get; init; } = DefaultLanguage;

    /// <summary>File name without extension, such as "lesson.m" or "lesson.cs".</summary>
    public string Stem => "lesson." + Language.Key;

    public string Url => $"/{Course}/lessons/{Id}";
    public string Notebook => Path.Combine(Folder, Stem + ".ipynb");
    public string Markdown => Path.Combine(Folder, Stem + ".md");
    public string ImagesName => Stem + "_images";
    public string Images => Path.Combine(Folder, ImagesName);
    public string MediaUrl(string name) => $"/media/{Course}/{Id}/{Language.Key}/{Uri.EscapeDataString(name)}";
    public bool Has(CourseLanguage language) => File.Exists(Path.Combine(Folder, $"lesson.{language.Key}.ipynb"));

    /// <summary>The same lesson in the chosen language; its own default when it has no version in that language.</summary>
    public Lesson In(CourseLanguage? language) =>
        this with { Language = language is not null && Has(language) ? language : DefaultLanguage };

    /// <summary>Address of this lesson that keeps the language and, if given, the view.</summary>
    public string Link(CourseLanguage language, string? view = null)
    {
        var query = string.Join('&', new[]
        {
            view is null ? null : "view=" + view,
            language == DefaultLanguage ? null : "lang=" + language.Key
        }.Where(part => part is not null));
        return query.Length == 0 ? Url : $"{Url}?{query}";
    }
}

public sealed record CoursePart(string Number, string Title, IReadOnlyList<Lesson> Lessons);

/// <summary>The figure on the front page of a course, taken from the images of one of its lessons.</summary>
public sealed record CourseFigure(string Lesson, string File, string Alt, string Caption);

/// <summary>What course.json says about a course. Everything is optional. <c>Language</c> is the one its lessons open in
/// ("cs" for a course written in C# first); without it, the first that a lesson has.</summary>
public sealed record CourseInfo(string? Title = null, string? Heading = null, string? Highlight = null,
    string? Summary = null, int Order = int.MaxValue, CourseFigure? Figure = null, string? Language = null);

public sealed class Course
{
    private readonly Dictionary<string, Lesson> lessons;

    internal Course(string slug, string folder, CourseInfo info, IReadOnlyList<CoursePart> parts)
    {
        Slug = slug;
        Folder = folder;
        Info = info;
        Parts = parts;
        All = parts.SelectMany(part => part.Lessons).ToArray();
        lessons = All.ToDictionary(lesson => lesson.Id);
    }

    public string Slug { get; }
    public string Folder { get; }
    public CourseInfo Info { get; }
    public string Title => Info.Title ?? CourseCatalog.Words(Path.GetFileName(Folder));
    public string Url => "/" + Slug;
    public IReadOnlyList<CoursePart> Parts { get; }
    public IReadOnlyList<Lesson> All { get; }
    public IEnumerable<CourseLanguage> Languages => CourseLanguage.All.Where(language => All.Any(lesson => lesson.Has(language)));
    public Lesson? Find(string? id) => id is null ? null : lessons.GetValueOrDefault(id);

    /// <summary>The figure of the front page, if the course names one and its file is there.</summary>
    public (Lesson Lesson, CourseFigure Figure)? Figure =>
        Info.Figure is { } figure && Find(figure.Lesson) is { } lesson && File.Exists(Path.Combine(lesson.Images, figure.File))
            ? (lesson, figure) : null;
}

/// <summary>Every folder of the content root that has a Lectures folder with lessons in it is a course.</summary>
public sealed partial class CourseCatalog
{
    private static readonly JsonSerializerOptions Json = new(JsonSerializerDefaults.Web);

    public CourseCatalog(IWebHostEnvironment host, IConfiguration config)
    {
        var root = Path.GetFullPath(config["Course:ContentRoot"] ?? "../..", host.ContentRootPath);
        if (!Directory.Exists(root))
            throw new DirectoryNotFoundException($"Course content folder does not exist: {root}");

        Courses = Directory.EnumerateDirectories(root)
            .Select(Load)
            .OfType<Course>()
            .OrderBy(course => course.Info.Order)
            .ThenBy(course => course.Slug, StringComparer.Ordinal)
            .ToArray();

        if (Courses.Count == 0)
            throw new InvalidOperationException($"Found no courses under {root}. Set Course:ContentRoot to the folder containing the course folders.");
    }

    public IReadOnlyList<Course> Courses { get; }
    public IEnumerable<Lesson> All => Courses.SelectMany(course => course.All);
    public Course? Find(string? slug) => Courses.FirstOrDefault(course => course.Slug == slug);
    public Lesson? Find(string? slug, string? id) => Find(slug)?.Find(id);

    private static Course? Load(string folder)
    {
        var lectures = Path.Combine(folder, "Lectures");
        if (!Directory.Exists(lectures))
            return null;

        // "LinearAlgebra" is served as /linear-algebra.
        var slug = Words(Path.GetFileName(folder)).ToLowerInvariant().Replace(' ', '-');
        var file = Path.Combine(folder, "course.json");
        var info = File.Exists(file) ? JsonSerializer.Deserialize<CourseInfo>(File.ReadAllText(file), Json)! : new CourseInfo();
        var first = CourseLanguage.From(info.Language);
        var parts = NumberedDirectories(lectures)
            .Select(part => new CoursePart(Number(part).ToString("00"), PartTitle(part),
                NumberedDirectories(part).Select(chapter => LoadLesson(slug, part, chapter, first)).OfType<Lesson>().ToArray()))
            .Where(part => part.Lessons.Count > 0)
            .ToArray();
        if (parts.Length == 0)
            return null;

        return new Course(slug, folder, info, parts);
    }

    private static Lesson? LoadLesson(string course, string part, string folder, CourseLanguage? first)
    {
        var language = CourseLanguage.All.OrderBy(item => item != first).FirstOrDefault(item => File.Exists(Path.Combine(folder, $"lesson.{item.Key}.ipynb")));
        if (language is null)
            return null;

        var id = $"{Number(part)}.{Number(folder)}";
        var export = Path.Combine(folder, $"lesson.{language.Key}.md");
        var heading = File.Exists(export) ? File.ReadLines(export).FirstOrDefault() : null;
        var title = heading?.TrimStart('#', ' ') ?? Humanize(folder);
        if (title.StartsWith(id + " ", StringComparison.Ordinal))
            title = title[(id.Length + 1)..];
        return new Lesson(course, id, title, folder, language);
    }

    // The heading of the part's README ("# Part 14. Sound, spectrum and equalisation"), else the folder name.
    private static string PartTitle(string folder)
    {
        var readme = Path.Combine(folder, "README.md");
        var heading = File.Exists(readme) ? File.ReadLines(readme).FirstOrDefault()?.TrimStart('#', ' ') : null;
        if (string.IsNullOrWhiteSpace(heading))
            return Humanize(folder);
        var dot = heading.IndexOf(". ", StringComparison.Ordinal);
        return heading.StartsWith("Part ", StringComparison.Ordinal) && dot > 0 ? heading[(dot + 2)..] : heading;
    }

    public static string? MediaType(string name) => Path.GetExtension(name).ToLowerInvariant() switch
    {
        ".png" => "image/png",
        ".svg" => "image/svg+xml",
        ".jpg" or ".jpeg" => "image/jpeg",
        ".wav" => "audio/wav",
        _ => null
    };

    /// <summary>"LinearAlgebra" as "Linear Algebra".</summary>
    internal static string Words(string name) => WordStart().Replace(name, " ");

    [GeneratedRegex("(?<=[a-z0-9])(?=[A-Z])")]
    private static partial Regex WordStart();

    private static IEnumerable<string> NumberedDirectories(string folder) =>
        Directory.EnumerateDirectories(folder)
            .Where(path => Number(path) > 0)
            .OrderBy(Number);

    private static int Number(string path) =>
        int.TryParse(Path.GetFileName(path).Split('-')[0], out var number) ? number : 0;

    private static string Humanize(string path)
    {
        var text = Path.GetFileName(path).Split('-', 2)[1].Replace('-', ' ');
        return text.Length > 0 ? char.ToUpperInvariant(text[0]) + text[1..] : text;
    }
}
