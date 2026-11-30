# 0009 — The portfolio's data.json is the source for resume facts

**Status:** Accepted. Supersedes the source-priority rule and the conflict list in [0004](0004-content-from-sources-no-invented-facts.md). The no-invented-facts rule in 0004 still applies.

## Context

ADR 0004 ranked the owner's brief above `new-portfolio-website/data.json`. The owner has since said the brief was wrong and that the portfolio is the better source. Some brief figures are not in `data.json` at all: the ~80% of ARR built, the ~1.5-month build, the 12-month contract delivered in ~4 months, and the ~$3.5M first milestone. Others conflicted with it: Cloud Engineer vs. Software Engineer, Monolith IDE on EKS and k3s vs. Docker Compose, and the Cloud Practitioner date.

## Decision

- `new-portfolio-website/data.json` is the source of truth for every resume fact: titles, dates, employers, locations, project stacks, certifications, clearance, education, and hackathon awards.
- Do not use figures or claims from the owner's brief that `data.json` does not contain, such as the ARR percentages, timelines, and dollar amounts, or the Terraform, EKS, k3s, SBOM, Azure, and CloudFormation claims.
- Use the old LaTeX resume only for template and layout, never for facts.
- If a fact the resume needs is missing from `data.json`, leave it out and say so in the final message. Ask the owner to add it to `data.json` if they want it on the resume.

## Consequences

- The resume now reads as Software Engineer at SBS, with the ARR, COSMOS, and FABRIC bullets taken from `data.json`.
- Dropping the brief's metrics makes the resume less numeric. That is the intended trade-off.
- Changes to facts go into `data.json` first, then the resume follows.

## Keywords

data.json, source of truth, portfolio, owner brief, metrics, resume facts, supersedes 0004
