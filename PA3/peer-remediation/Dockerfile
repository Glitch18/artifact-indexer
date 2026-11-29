# AI Contribution Weight: 100% AI Generated / 0% Human Refactored; review pending.
FROM mcr.microsoft.com/dotnet/sdk:10.0@sha256:8c6edfb26c85153f236d26efebd9ad349aec403583f343f201ee67838b23658d AS build
WORKDIR /src
COPY global.json Directory.Build.props ./
COPY secure-codebase/src/ResourceHub.Api/ ./ResourceHub.Api/
RUN dotnet restore ResourceHub.Api/ResourceHub.Api.csproj --locked-mode
RUN dotnet publish ResourceHub.Api/ResourceHub.Api.csproj -c Release --no-restore -o /out /p:UseAppHost=false
FROM mcr.microsoft.com/dotnet/aspnet:10.0@sha256:aac50ceef10391e78a899e3d2ccd00bbafa2dcb56ccf4586cbccf00edb84fc21
WORKDIR /app
ENV ASPNETCORE_HTTP_PORTS=8080
COPY --from=build /out .
USER $APP_UID
ENTRYPOINT ["dotnet", "ResourceHub.Api.dll"]
