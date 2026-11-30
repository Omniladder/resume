# 0011 — Owner-supplied accomplishments may go on the resume even when data.json lacks them

**Status:** Accepted. Carves an exception out of [0009](0009-portfolio-data-json-is-the-source.md) for accomplishments the owner states directly.

## Context

ADR 0009 dropped brief figures that `data.json` did not contain. That removed real accomplishments the owner did work on: the 12-month ARR fixed-price contract delivered in 5 months, and the main backend work on ARR (most of its backend, the policy engine, and the data ingestion system). The owner said the resume made them look worthless.

## Decision

- Facts the owner states directly about their own work go on the resume, even when `data.json` does not have them. Use the owner's wording for the figures, such as "5 months".
- Do not invent figures. If the owner has not given a number, do not add one.
- Facts from `data.json` still take priority when the owner's statement conflicts with them, and the conflict is flagged in the final message.
- Remove GPA and Dean's List from the resume at the owner's request. Keep "cum laude" in the degree line.

## Consequences

- The ARR bullets and the 12-month contract line now reflect the owner's account. `data.json` still shows a shorter role description, and the owner has been told.
- Accomplishments the owner has not confirmed should be asked about, not added.

## Keywords

owner-supplied facts, ARR, fixed-price contract, data.json exception, GPA removal, supersedes parts of 0009
