# 0004 — Resume content comes from known sources, and no facts are invented

**Status:** Accepted

## Context

The resume is written in a confident, impact-first voice. That voice is only safe if every metric, title, date, and technology is traceable to a source. Sources, in priority order:

1. The owner's direct brief for this resume (ARR figures, certifications, role framing, section order).
2. The portfolio at `new-portfolio-website/data.json`, which is the most detailed record of projects, hackathons, and dates.
3. The old resumes in `old/`, for history and phrasing only.

Where these disagree, the conflict must be surfaced, not silently resolved.

## Decision

- Do not invent metrics, titles, employers, dates, or technologies. Hype what is in the sources, not what is plausible.
- Keep the strong verbs and the impact framing (Built, Delivered, Led), but only with numbers the owner has supplied.
- When sources disagree, use the owner's brief for this resume, note the conflict in the final message, and flag it for the owner to confirm before the resume is sent. Known conflicts at time of writing:
  - Job title: brief says "Cloud Engineer"; `data.json` says "Software Engineer". Resume uses "Cloud Engineer".
  - Cloud Practitioner date: brief says all certifications were earned in 2026; `data.json` says July 2025. Resume uses July 2025.
  - Phone number: `data.json` and the old LaTeX resume differ. Resume uses `data.json`.
  - Monolith IDE stack: brief says EKS, k3s, Terraform, and SAST/SBOM; `data.json` says Docker Compose and Nginx. Resume uses the brief and needs confirmation.
- Leave out personal items that are not resume content, such as job-search counts and quotes about the owner.

## Consequences

- Every bullet traces to a source. Adding a new claim means adding it to a source first, or asking the owner.
- When the owner resolves a conflict, record the decision here as a new ADR. Do not edit this one.

## Keywords

content sourcing, truthfulness, metrics, conflicts, data.json, owner brief, invented facts
