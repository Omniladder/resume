# 0013 — Cut low-signal skills and bullets; keep Kubernetes visible

**Status:** Accepted. Content scope decision; does not change layout rules in 0008 or 0012.

## Context

The owner asked to trim entries employers are unlikely to value and to keep Kubernetes, which they say employers care about.

## Decision

- Removed from Languages: R, HTML/CSS, Haskell.
- Removed from Technologies: Sequelize.
- Removed the Kysely migration bullet from SBS and the one-command deploy bullet from Monolith IDE.
- Kubernetes stays in the Chapp heading and the Softwares row. Chapp's third bullet is a Kubernetes deployment with an Ingress and an HPA, with GitHub Actions building the containers. It replaces the session-auth bullet.
- Certifications, ARR, COSMOS, FABRIC, the chess-bot technique bullets, and the awards are unchanged.

## Consequences

- Kubernetes now appears in three places: Chapp heading, Chapp bullet, and Softwares.
- The removed languages and the Sequelize entry can be re-added if the owner asks. The source repos still show them.

## Keywords

skills trimming, Kubernetes, employer signal, Languages, Technologies, Chapp, scope
