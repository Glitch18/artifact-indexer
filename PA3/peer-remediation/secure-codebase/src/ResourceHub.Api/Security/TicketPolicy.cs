// AI Contribution Weight: 100% AI Generated / 0% Human Refactored; review pending.
using ResourceHub.Api.Domain;
using ResourceHub.Api.Services;

namespace ResourceHub.Api.Security;

public static class TicketPolicy
{
    // Scope reads before pagination/counting; do not leak another group's totals.
    public static IQueryable<Ticket> VisibleTo(IQueryable<Ticket> query, Actor actor) => actor.Role switch
    {
        UserRole.Administrator or UserRole.ItDirector => query,
        UserRole.CourseInstructor => query.Where(t => t.RequesterId == actor.Id || t.CourseId == actor.CourseId && t.CourseId != null),
        UserRole.LabAdvisor => query.Where(t => t.RequesterId == actor.Id || t.ResearchLabId == actor.ResearchLabId && t.ResearchLabId != null),
        _ => query.Where(_ => false),
    };
}
