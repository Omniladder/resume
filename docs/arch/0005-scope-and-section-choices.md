# 0005 — Scope: what goes on the resume and what stays out

**Status:** Accepted

## Context

The source material covers far more than one page. Choosing what to keep is a decision with lasting effects on how the resume reads.

## Decision

- The headline is the owner's role and clearance: "Cloud Engineer | Active TOP SECRET Clearance".
- Experience covers SBS only, with ARR as the centerpiece, COSMOS next, and FABRIC and daily stack after. Tutoring and the sysadmin role are removed.
- Certifications are listed by date, with Solutions Architect Professional marked as in progress.
- Projects are Monolith IDE, Attention Chess Bot, and Chapp. Other `data.json` projects are not on the resume.
- Skills are grouped into three rows: cloud and IaC, languages and data, and CI/CD and security.
- Education is kept short: the degree, GPA and honors, and hackathon awards (three category wins across five hackathons).
- Personal activities, the homelab, and the job-application count are not on the resume.

## Consequences

- Dropping a project or role from the resume does not delete it from `data.json` or the portfolio. The resume is a separate, tighter view of the same record.
- Adding a section, or moving the order, means a new ADR.

## Keywords

scope, sections, section order, experience, projects, education, hackathon awards, what to cut
