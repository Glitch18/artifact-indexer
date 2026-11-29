// PA3 modification: Codex, 2026-11-29; 100% AI changes / 0% human refactoring; review pending.
// Earlier verification/header claims below describe the peer PA2 baseline only.
// Tool: Claude Code (Claude Opus 5.5)
// Language stack: C# / ASP.NET Core (.NET 10), PostgreSQL 18, EF Core
// Prompt Summary: "Remove 'public partial class Program;' so Semgrep's C# parser can read the file, if tests still build without it"
// AI Contribution: Application entry point: services, JSON options, startup migration, routes (~100%)
// Human Modifications: None (review only)
// Verification: Release build (0 warnings); WebApplicationFactory<Program> tests against PostgreSQL 18 (123 passed, 0 failed, 0 skipped); Semgrep 1.180.0 p/csharp: 0 parse errors; reviewed by me 2026-11-15
// Confidence: High

using System.Text.Json;
using System.Text.Json.Serialization;
using Microsoft.EntityFrameworkCore;
using ResourceHub.Api.Data;
using ResourceHub.Api.Endpoints;
using System.Threading.RateLimiting;
using Microsoft.AspNetCore.RateLimiting;

var builder = WebApplication.CreateBuilder(args);
builder.WebHost.ConfigureKestrel(options => options.Limits.MaxRequestBodySize = 1024 * 1024);
ResourceHub.Api.Security.JwtSecurity.AddLocalJwt(builder);
ResourceHub.Api.Security.FieldVault.Initialize(builder.Configuration["ENCRYPTION_KEY_FILE"] ?? throw new InvalidOperationException("ENCRYPTION_KEY_FILE required"));

var connectionString = builder.Configuration.GetConnectionString("HubDb");
if (string.IsNullOrWhiteSpace(connectionString))
{
    throw new InvalidOperationException("Connection string 'ConnectionStrings:HubDb' is not configured.");
}

builder.Services.AddDbContext<HubDbContext>(options => options.UseNpgsql(connectionString));
builder.Services.AddSingleton(TimeProvider.System);
builder.Services.AddScoped<ResourceHub.Api.Services.AllocationService>();
builder.Services.AddProblemDetails();
builder.Services.AddRateLimiter(options =>
{
    options.RejectionStatusCode = StatusCodes.Status429TooManyRequests;
    options.GlobalLimiter = PartitionedRateLimiter.Create<HttpContext, string>(_ =>
        RateLimitPartition.GetConcurrencyLimiter("global", _ => new ConcurrencyLimiterOptions { PermitLimit = 16, QueueLimit = 0 }));
});
builder.Services.ConfigureHttpJsonOptions(options =>
{
    options.SerializerOptions.Converters.Add(new JsonStringEnumConverter(JsonNamingPolicy.SnakeCaseLower, allowIntegerValues: false));
    options.SerializerOptions.DefaultIgnoreCondition = JsonIgnoreCondition.WhenWritingNull;
    options.SerializerOptions.UnmappedMemberHandling = JsonUnmappedMemberHandling.Disallow;
});

var app = builder.Build();

app.UseExceptionHandler();
app.UseAuthentication();
app.UseAuthorization();
app.UseRateLimiter();
app.Use(async (context, next) => {
    context.Response.Headers.CacheControl = "no-store";
    context.Response.Headers.XContentTypeOptions = "nosniff";
    await next();
});
app.UseStatusCodePages();

// Create or upgrade the schema (and the static mock data) before serving requests.
// If the database is down, keep running so /api/v1/health can report 503.
using (var scope = app.Services.CreateScope())
{
    var db = scope.ServiceProvider.GetRequiredService<HubDbContext>();
    try
    {
        await db.Database.EnsureCreatedAsync();
    }
    catch (Exception ex) when (ex is Npgsql.NpgsqlException or TimeoutException or InvalidOperationException)
    {
        app.Logger.LogError(ex, "Database migration failed at startup; the service will report unhealthy until the database is reachable.");
    }
}

app.MapHealthEndpoints();
app.MapAssetEndpoints();
app.MapTicketEndpoints();
app.MapAllocationEndpoints();

await app.RunAsync();
