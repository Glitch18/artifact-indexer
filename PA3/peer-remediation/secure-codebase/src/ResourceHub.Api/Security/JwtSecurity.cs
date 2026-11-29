// AI Contribution Weight: 100% AI Generated / 0% Human Refactored; review pending.
// Same brief: PA3/prompt-architecture.md; peer domain adaptation, 2026-11-29.
using System.Security.Claims;
using System.Text.Json;
using Microsoft.AspNetCore.Authentication.JwtBearer;
using Microsoft.AspNetCore.Authorization;
using Microsoft.IdentityModel.Tokens;

namespace ResourceHub.Api.Security;

public static class JwtSecurity
{
    public static void AddLocalJwt(this WebApplicationBuilder builder)
    {
        var path = builder.Configuration["JWT_JWKS_FILE"] ?? throw new InvalidOperationException("JWT_JWKS_FILE required");
        var jwks = new JsonWebKeySet(File.ReadAllText(path));
        var keys = jwks.Keys.Where(k => k.Kty is "RSA" or "EC" && k.Use is null or "sig").ToArray();
        if (keys.Length == 0 || keys.Any(k => string.IsNullOrEmpty(k.Kid) || k.HasPrivateKey)
            || keys.Select(k => k.Kid).Distinct().Count() != keys.Length)
            throw new InvalidOperationException("Unique public JWKS keys required");
        builder.Services.AddAuthentication(JwtBearerDefaults.AuthenticationScheme).AddJwtBearer(options =>
        {
            options.MapInboundClaims = false;
            options.IncludeErrorDetails = false;
            options.TokenValidationParameters = new TokenValidationParameters
            {
                ValidateIssuerSigningKey = true, RequireSignedTokens = true,
                ValidateIssuer = true, ValidIssuer = builder.Configuration["JWT_ISSUER"] ?? "http://localhost:9000",
                ValidateAudience = true, ValidAudience = builder.Configuration["JWT_AUDIENCE"] ?? "cs763-api",
                ValidateLifetime = true, RequireExpirationTime = true, ClockSkew = TimeSpan.Zero,
                ValidAlgorithms = [SecurityAlgorithms.RsaSha256, SecurityAlgorithms.EcdsaSha256],
                IssuerSigningKeyResolver = (_, _, kid, _) => keys.Where(k => k.Kid == kid),
                NameClaimType = "sub", RoleClaimType = "roles",
            };
            options.Events = new JwtBearerEvents
            {
                OnMessageReceived = context =>
                {
                    var authorization = context.Request.Headers.Authorization.ToString();
                    if (!authorization.StartsWith("Bearer ", StringComparison.OrdinalIgnoreCase)) return Task.CompletedTask;
                    var token = authorization[7..].Trim();
                    try
                    {
                        if (token.Length > 8192) throw new FormatException();
                        var parts = token.Split('.');
                        if (parts.Length != 3) throw new FormatException();
                        using var header = JsonDocument.Parse(Base64UrlEncoder.DecodeBytes(parts[0]));
                        if (new[] { "jku", "jwk", "x5u", "x5c", "crit", "b64" }.Any(p => header.RootElement.TryGetProperty(p, out _)))
                            throw new FormatException();
                        using var payload = JsonDocument.Parse(Base64UrlEncoder.DecodeBytes(parts[1]));
                        foreach (var claim in new[] { "exp", "iat", "nbf" })
                            if (payload.RootElement.TryGetProperty(claim, out var value) && !value.TryGetInt64(out _)) throw new FormatException();
                        if (payload.RootElement.TryGetProperty("iat", out var issued) && issued.GetInt64() > DateTimeOffset.UtcNow.ToUnixTimeSeconds())
                            throw new FormatException();
                    }
                    catch (Exception ex) when (ex is FormatException or JsonException or InvalidOperationException or ArgumentException)
                    {
                        context.Fail("Invalid token");
                    }
                    return Task.CompletedTask;
                },
                OnTokenValidated = context =>
                {
                    if (!Guid.TryParse(context.Principal?.FindFirstValue("sub"), out _)) context.Fail("Invalid subject");
                    return Task.CompletedTask;
                },
            };
        });
        builder.Services.AddAuthorization(options => options.FallbackPolicy = new AuthorizationPolicyBuilder().RequireAuthenticatedUser().Build());
    }
}
