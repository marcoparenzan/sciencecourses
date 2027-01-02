using System.Net;
using System.Text.RegularExpressions;
using Courses.Web;
using Microsoft.AspNetCore.Mvc.Testing;
using Microsoft.Extensions.DependencyInjection;

namespace Courses.Web.Tests;

/// <summary>Opens the whole course through the application: every lesson page, its notebook view, its figures and links.</summary>
public class CourseTests(WebApplicationFactory<Program> app) : IClassFixture<WebApplicationFactory<Program>>
{
    private CourseCatalog Catalog => app.Services.GetRequiredService<CourseCatalog>();

    [Fact]
    public void TheElectronicsCourseHasEveryPartAndLessonInThreeLanguages()
    {
        var course = Catalog.Find("electronics")!;
        Assert.Equal(31, course.Parts.Count);
        Assert.Equal(302, course.All.Count);
        Assert.Equal("Sensors, measurement and tolerances", course.Parts[17].Title);
        Assert.Equal("Lines, coupling and decoupling", course.Parts[18].Title);
        Assert.Equal("Machines and magnetics", course.Parts[19].Title);
        Assert.Equal("Radio frequency and phase-locked loops", course.Parts[20].Title);
        Assert.Equal("Components and wiring", course.Parts[21].Title);
        Assert.Equal("Thyristors and protection", course.Parts[22].Title);
        Assert.Equal("Light", course.Parts[23].Title);
        Assert.Equal("Sensors in practice", course.Parts[24].Title);
        Assert.Equal("Hands-on", course.Parts[25].Title);
        Assert.Equal("Digital in practice", course.Parts[26].Title);
        Assert.Equal("Microcontrollers", course.Parts[27].Title);
        Assert.Equal("Programmable logic", course.Parts[28].Title);
        Assert.Equal("Motors and audio", course.Parts[29].Title);
        Assert.Equal("Modular electronics", course.Parts[30].Title);
        Assert.Equal("Sound, spectrum and equalisation", course.Parts[13].Title);
        Assert.All(course.All, lesson => Assert.All(CourseLanguage.All, language =>
        {
            Assert.True(lesson.Has(language), $"{lesson.Id} has no lesson.{language.Key}.ipynb");
            Assert.True(File.Exists(lesson.In(language).Markdown), $"{lesson.Id} has no lesson.{language.Key}.md");
        }));
    }

    [Fact]
    public void TheLinearAlgebraCourseIsInCSharpFirst()
    {
        var course = Catalog.Find("linear-algebra")!;
        Assert.Equal(26, course.Parts.Count);
        Assert.Equal(253, course.All.Count);
        Assert.All(course.All, lesson => Assert.Equal(CourseLanguage.CSharp, lesson.DefaultLanguage));
        // The MatSharp and PySharp twins arrive part by part: every notebook that is there has its page.
        Assert.All(course.All, lesson => Assert.All(CourseLanguage.All.Where(lesson.Has), language =>
            Assert.True(File.Exists(lesson.In(language).Markdown), $"{lesson.Id} has no lesson.{language.Key}.md")));
    }

    [Fact]
    public void TheElectromagnetismCourseIsInCSharpAndPySharp()
    {
        var course = Catalog.Find("electromagnetism")!;
        Assert.Equal(10, course.Parts.Count);
        Assert.Equal(82, course.All.Count);
        Assert.All(course.All, lesson => Assert.Equal(CourseLanguage.CSharp, lesson.DefaultLanguage));
        Assert.All(course.All, lesson => Assert.All([CourseLanguage.CSharp, CourseLanguage.PySharp], language =>
            Assert.True(lesson.Has(language) && File.Exists(lesson.In(language).Markdown), $"{lesson.Id} lacks {language.Label}")));
    }

    [Fact]
    public async Task TheFrontPagesLeadToTheCourses()
    {
        var client = app.CreateClient();
        var home = await client.GetStringAsync("/");
        foreach (var course in Catalog.Courses)
        {
            Assert.Contains($"href=\"{course.Url}\"", home);
            var page = await client.GetStringAsync(course.Url);
            Assert.Contains($"href=\"{course.All[0].Url}\"", page);
            Assert.NotNull(course.Figure);
            var (lesson, figure) = course.Figure!.Value;
            using var image = await client.GetAsync(lesson.MediaUrl(figure.File));
            Assert.Equal(HttpStatusCode.OK, image.StatusCode);
        }

        foreach (var url in new[] { "/no-such-course", "/linear-algebra/labs", "/linear-algebra/lessons/99.1" })
        {
            using var response = await client.GetAsync(url);
            Assert.Equal(HttpStatusCode.NotFound, response.StatusCode);
        }
    }

    [Theory]
    [InlineData("/labs", "/electronics/labs")]
    [InlineData("/lessons/2.3?view=notebook&lang=py", "/electronics/lessons/2.3?view=notebook&lang=py")]
    [InlineData("/notebooks/2.3?lang=cs", "/electronics/notebooks/2.3?lang=cs")]
    public async Task TheOldAddressesStillLeadToElectronics(string old, string now)
    {
        var client = app.CreateClient(new() { AllowAutoRedirect = false });
        using var response = await client.GetAsync(old);
        Assert.Equal(HttpStatusCode.MovedPermanently, response.StatusCode);
        Assert.Equal(now, response.Headers.Location?.OriginalString);
    }

    [Fact]
    public void AnExecutedNotebookGivesItsTextPicturesAndSounds()
    {
        const string json = """
            {"cells":[{"cell_type":"code","source":["1"],"metadata":{"vscode":{"languageId":"ndsharp"}},"outputs":[
              {"output_type":"display_data","data":{"text/plain":"x = 1"}},
              {"output_type":"display_data","data":{"image/png":"AAAA"}},
              {"output_type":"display_data","data":{"text/html":"<svg xmlns='http://www.w3.org/2000/svg'></svg>"}},
              {"output_type":"display_data","data":{"text/html":"<audio controls src=\"data:audio/wav;base64,UklGRg==\"></audio>"}},
              {"output_type":"display_data","data":{"text/html":"<script>alert(1)</script>"}}]}]}
            """;

        var cell = Assert.Single(NotebookCells.Read(json, embeddedMedia: true));

        Assert.Equal(["x = 1"], cell.Output);
        Assert.Equal("ndsharp", cell.Language);
        Assert.Equal([false, false, true], cell.Media.Select(media => media.IsAudio));
        Assert.All(cell.Media, media => Assert.StartsWith("data:", media.Url));
        Assert.Empty(Assert.Single(NotebookCells.Read(json)).Media);
    }

    [Fact]
    public async Task EveryLabHasItsPage()
    {
        var client = app.CreateClient();
        var list = await client.GetStringAsync("/electronics/labs");
        foreach (var lab in Courses.Web.Labs.LabCatalog.All)
        {
            var lesson = Catalog.Find(lab.Course, lab.LessonId)!;
            var url = lesson.Link(lesson.DefaultLanguage, "lab");
            Assert.Contains($"href=\"{url}\"", list);
            var html = await client.GetStringAsync(url);
            Assert.Contains("lab-controls", html);
            Assert.Contains("lab-chart", html);
        }
    }

    [Fact]
    public async Task EveryLessonOpensWithItsFiguresAndLinks()
    {
        var client = app.CreateClient();
        var problems = new List<string>();
        var media = new HashSet<string>();
        var links = new HashSet<string>();

        foreach (var lesson in Catalog.All)
            foreach (var url in CourseLanguage.All.Where(lesson.Has).SelectMany(language => new[] { lesson.Link(language), lesson.Link(language, "notebook") }))
            {
                var response = await client.GetAsync(url);
                if (response.StatusCode != HttpStatusCode.OK)
                {
                    problems.Add($"{url}: {(int)response.StatusCode}");
                    continue;
                }
                var html = await response.Content.ReadAsStringAsync();
                var shown = url.Split("lang=") is [_, var key] ? key : lesson.DefaultLanguage.Key;
                if (Regex.IsMatch(html, $"src=\"/media/{lesson.Course}/{lesson.Id}/(?!{shown}/)"))
                    problems.Add($"{url}: shows a figure of another language");
                if (html.Contains("href=\"\""))
                    problems.Add($"{url}: a link leads nowhere");
                foreach (Match match in Regex.Matches(html, "(?:src|href)=\"(/media/[^\"]+)\""))
                    media.Add(match.Groups[1].Value);
                foreach (Match match in Regex.Matches(html, "href=\"(/[a-z-]+/lessons/[^\"#]+)"))
                    links.Add(WebUtility.HtmlDecode(match.Groups[1].Value));
            }

        foreach (var url in media.Concat(links.Where(link => !link.Contains('?'))))
        {
            using var response = await client.GetAsync(url, HttpCompletionOption.ResponseHeadersRead);
            if (response.StatusCode != HttpStatusCode.OK)
                problems.Add($"{url}: {(int)response.StatusCode}");
        }

        Assert.True(media.Count(url => url.Contains("/m/")) > 300, $"only {media.Count} figures found");
        Assert.True(media.Count(url => url.Contains("/py/")) > 300, "too few PySharp figures");
        Assert.True(media.Count(url => url.Contains("/cs/")) > 500, "too few C# figures");
        Assert.Empty(problems);
    }
}
