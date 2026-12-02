# Model routing

<!-- Optional when using one model in separate contexts. Keep concrete model names, hosts and
data boundaries here in the project—never in rules or shared skills. Update when models change. -->

## Models, hosts and data boundaries

| Tier | Model and effort | Host / tool surface | Account or cost | Allowed code and data |
|---|---|---|---|---|
| Strongest | | | | |
| Mid | | | | |
| Fast | | | | |
| Local-only | | | | |

<!-- Host surface: repo+shell (can run checks), IDE, local-LLM, or chat-only (no repo execution).
Only assign roles a host can verify; keep sensitive/restricted paths off cloud providers. -->

## Roles

| Role | Target tier | Independent / fallback rule | Notes from outcomes |
|---|---|---|---|
| Design and specification | Strongest | Escalate to human on unresolved ambiguity | |
| Acceptance tests | Strong or Mid | Separate context from implementation; check types/lints first | |
| Implementation | Mid (Strongest for security/concurrency) | Same-tier peer or wait if quota runs out | |
| Review | Strongest | Different model family from author when available | |
| Search, checks, local drafts | Fast or Local-only | Deterministic checks still govern | |

## When an allowance runs out

<!-- Keep a reserve for review and the final check. On exhaustion: switch to an approved
same-tier peer, wait, or hand off blocked—never silently skip review or drop below the tier. -->

## Providers allowed to receive our code

<!-- List approved cloud providers and paths that must remain local-only (e.g. secrets, red zones,
regulated or proprietary data). Never probe accounts or store credentials here. -->
