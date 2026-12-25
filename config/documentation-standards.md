# Evidence and updates

Use stable IDs and relative paths. Keep confidential evidence in its approved system and link only a safe reference. Separate observed facts, proposals and unresolved questions. Update docs in the same change as verified behavior.

| Trigger | Artifact and owner |
| --- | --- |
| Requirement or status change | Coordinator updates the task record, regenerates its report and handoff |
| Contract, field or failure change | Implementer updates [API](../templates/api-template.md) examples, schemas, consumers and deprecation window |
| Persistence change | Database owner updates [schema](../templates/database-template.md), validation and recovery |
| Cross-module decision | Architect adds an [ADR](../templates/adr-template.md) and supersedes prior decisions by link |
| User-visible change | Author adds an unreleased [changelog](../templates/changelog-template.md) entry with requirement ID |
| Verification or release review | QA records outcomes, security and reviewer record findings, coordinator records decision and constraints |

Compare examples to the actual implementation or mark them proposed. Check local links and remove stale claims. Keep generated reports reproducible from the task JSON. Store lasting lessons with evidence and an applicability limit.
