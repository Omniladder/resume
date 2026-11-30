# 0012 — Technical Skills uses the old LaTeX layout; Monolith IDE date removed

**Status:** Accepted. Supersedes the skills layout in the body of `latex/resume.tex` as built before this change. Certification and Experience layout are unchanged.

## Context

The owner asked for the Technical Skills section to match the old LaTeX resume (`old/LATEX/resume.tex`), which uses one labeled row per category. The earlier rows were too large and bulky. The owner also asked for Docker Sandbox, Claude Code, Codex, CloudFormation, and AWS CDK to be listed.

## Decision

- Technical Skills has four rows in the old layout: Cloud & IaC, Technologies, Softwares, and Languages. Each row uses the label-and-colon style of the old resume and fits on one line.
- Cloud & IaC lists AWS CDK and CloudFormation, which the owner uses.
- Softwares includes Docker Sandbox, Claude Code, and Codex.
- The Monolith IDE project heading has no date. The stack in its heading comes from the project README.
- Certifications keep the issuer after the name, separated by a vertical bar, and the date on the right.

## Consequences

- The skills rows are short enough to fit one line each. A new skill that would make a row wrap should replace a weaker one in the same row, not add a second line.
- The colon after each label is part of the old layout. Remove it only if the owner asks.

## Keywords

technical skills, old layout, CDK, CloudFormation, Docker Sandbox, Claude Code, Codex, Monolith IDE date, certifications issuer
