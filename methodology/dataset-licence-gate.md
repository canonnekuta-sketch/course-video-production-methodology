# Dataset licence gate

Verify a dataset licence directly at source before training on it or publishing work derived from it. A mirror card alone is not verification.

## Triangulate three sources

1. Dataset card or catalogue record.
2. Paper or official documentation.
3. Upstream source the dataset was derived from.

Record each licence statement with its URL and date checked. Separate code licence from data licence; a permissive code licence does not license the data.

## Confirm at the direct source

- Read the licence field on the official dataset page and, where available, its API record.
- Record exact values: title, contributor, source, licence identifier, licence title, licence link, resource name and last modified date.
- Do not claim a licence version the dataset field does not state. If the field says CC BY with no version, credit CC BY and link the licence; do not report CC BY 4.0 as dataset-explicit.
- A blocked page fetch is not verification. Use the official API or another direct official route, or stop and report the blocker.

## Resolve conflicts by the strictest reading

- Where card, paper and upstream disagree, plan under the strictest compliant reading: attribution, non-commercial and share-alike terms all apply until resolved.
- An unresolved conflict means do not train and do not publish derived rows. Escalate to the owner with the three statements side by side.
- Evidence pattern: a card claiming MIT, a paper stating CC BY-NC for datasets with MIT for code only, and upstream CC BY-SA is a stop, not a choice of the friendliest term.

## Before training

- Draft the attribution line: source and contributor names, dataset title and link, licence link, and a statement of changes made.
- Confirm the planned use fits the terms, including commercial use, redistribution of derived rows, and model or adapter release.
- Where terms are conditional or no explicit licence field exists, record the safe route: official file only, credit with link, minimal excerpts, no derived dataset release, or written clarification from the publisher.
- Freeze the licence evidence with the dataset manifest so the package description can quote it without re-checking from memory.

## Acceptance criteria

- Licence evidence file names all three sources or states why one does not exist.
- Attribution line drafted before any training launch.
- Owner decision recorded for any conflict, conditional route or dropped dataset.
