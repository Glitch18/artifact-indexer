// PA3 modification: Codex, 2026-11-29; 100% AI changes / 0% human refactoring; review pending.
// Earlier verification/header claims below describe the peer PA2 baseline only.
// Tool: Claude Code (Claude Opus 5.5)
// Language stack: C# / ASP.NET Core (.NET 10), PostgreSQL 18, EF Core
// Prompt Summary: "Build the Resource Allocation & Help Desk Hub from spec-domain2.md, test first"
// AI Contribution: Resolves the calling mock user from X-User-Id and checks their role (~100%)
// Human Modifications: None (review only)
// Verification: Role tests in AssetCrudTests, TicketTests, AllocationTests; reviewed by me 2026-11-15: auth out of scope note interesting, as is X-User-id
// Confidence: Medium (stand-in for real authentication, which is out of scope)

using Microsoft.EntityFrameworkCore;
using ResourceHub.Api.Data;
using ResourceHub.Api.Domain;

namespace ResourceHub.Api.Services;

public sealed record Actor(Guid Id, string Name, UserRole Role, Guid? CourseId, Guid? ResearchLabId);

/// <summary>
/// PA3 resolves only the cryptographically verified sub to a seeded local user.
/// Local database roles and affiliations remain authoritative; X-User-Id is ignored.
/// </summary>
public static class Actors
{
    public const string Header = "X-User-Id";

    public static async Task<(Actor? Actor, IResult? Error)> RequireAsync(
        HttpContext http, HubDbContext db, CancellationToken ct, params UserRole[] allowed)
    {
        var raw = http.User.FindFirst("sub")?.Value;
        if (http.User.Identity?.IsAuthenticated != true || !Guid.TryParse(raw, out var userId))
        {
            return (null, Problems.Unauthorized("Verified identity required."));
        }

        var user = await db.Users.AsNoTracking().FirstOrDefaultAsync(u => u.Id == userId, ct);
        if (user is null)
        {
            return (null, Problems.Unauthorized("Unknown verified identity."));
        }

        var actor = new Actor(user.Id, user.Name, user.Role, user.CourseId, user.ResearchLabId);
        if (allowed.Length > 0 && !allowed.Contains(user.Role))
        {
            return (actor, Problems.Forbidden($"This action needs one of these roles: {string.Join(", ", allowed)}."));
        }

        return (actor, null);
    }
}

/// <summary>RFC 7807 problem responses used across the endpoints.</summary>
public static class Problems
{
    public static IResult NotFound(string title) =>
        Results.Problem(statusCode: StatusCodes.Status404NotFound, title: title);

    public static IResult Conflict(string title, string? detail = null, IDictionary<string, object?>? extensions = null) =>
        Results.Problem(statusCode: StatusCodes.Status409Conflict, title: title, detail: detail, extensions: extensions);

    public static IResult Unauthorized(string detail) =>
        Results.Problem(statusCode: StatusCodes.Status401Unauthorized, title: "Unknown caller.", detail: detail);

    public static IResult Forbidden(string detail) =>
        Results.Problem(statusCode: StatusCodes.Status403Forbidden, title: "Not allowed.", detail: detail);

    public static IResult BadRequest(string field, string message) =>
        Results.ValidationProblem(new Dictionary<string, string[]> { [field] = [message] });
}
