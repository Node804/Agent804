---
name: route
description: Set up or update multi-model and local-LLM routing in docs/model-routing.md and root AGENTS.md once agreed, recommend host surfaces and effort settings per role using the models the user actually has, and plan independent handoffs. Never launches a model or spends allowance.
---

# Route work to models

Routing is a scored module (`WK-7`) when multiple development models or a spend budget apply;
one model in separate contexts is always enough. Write to the user in plain English—never show
naked rule IDs.

This skill recommends and, once agreed, writes or updates the repository's routing record. It
never launches models or hosts, changes accounts or settings, asks for credentials, probes paid
APIs, or sends repository content to an unapproved provider.

**Templates:** Claude Code `${CLAUDE_PLUGIN_ROOT}/templates/model-routing.md`; other agents
`../../templates/model-routing.md` from this file.

## 1. Find out what is available

- Read `docs/model-routing.md` (if present), root `AGENTS.md` and `docs/security.md` for
  existing assignments, approved providers and any local-only/confidential boundaries.
- If unknown, ask first for: available hosts and models (`Claude Code`, `Codex`, `Grok`,
  `Gemini`, local LLMs), desired role assignments (design/spec, tests, implementation, review,
  routine work) and allowed providers or local-only paths. Treat allowance or budget constraints
  as optional context when applicable—do not open with a billing question. Never ask for
  credentials; catalogue presence is not access.
- Match host surfaces (`docs/agent-host.md`): a chat-only host cannot run `CK-1`, and a small
  local LLM without reliable multi-file/tool support cannot fill `Strongest` design or review.

## 2. Recommend tiers, pairing and boundaries

Map available models to `Strongest`, `Mid`, `Fast` and (where needed) `Local-only`:

| Role | Tier |
|---|---|
| Design, specification, architecture | Strongest |
| Review | Strongest; different model from the author (prefer a different family) |
| Acceptance tests | Strong or Mid; pass independent validity checks (TS-7) |
| Implementation | Mid, raised to Strongest for security, concurrency or cross-module work |
| Search, running checks, mechanical edits, local drafts | Fast or Local-only |

Keep shared kit rules and root `AGENTS.md` tier-based with zero concrete model names; concrete
model names belong only in `docs/model-routing.md`. Give the model, host, effort setting,
reviewer pairing and one-line reason per role. Never send confidential or local-only paths to
external cloud providers. Re-check `AGENTS.md` rules when switching to newer models (`MS-3`).

Require review on a different model from the author (preferring a different family where
available and following recorded pairing rules). Keep a reserve for review and the final check
when budgets apply; if an allowance runs out, switch to an approved same-tier peer, wait, or
hand off blocked—never silently skip review, drop below the role's tier, or fall back to
unapproved paid usage.

Pre-flight mismatch pauses apply only before specification and review. Routine work (search,
checks, mechanical edits and ordinary implementation) stays quiet; red-zone edits still follow
the project's risk-zone stop rules even when the model matches.

## 3. Write the repository record once agreed

Whether or not a feature was named, once the developer agrees the role map, pairing and allowed
providers (GR-7):

1. Create or update `docs/model-routing.md` from `templates/model-routing.md` with concrete
   models, hosts, effort, reviewer pairing, approved providers/local-only paths, fallback rules
   and the pre-flight exemption contract.
2. Add a concise, model-name-free routing pointer in root `AGENTS.md` (never only in an unloaded
   secondary doc): point to `docs/model-routing.md`, enforce allowed-provider/local-only
   boundaries, require a pre-flight check before specification or review (pausing for a scoped
   human exemption on role/observable-effort mismatch, same-model or unrecorded-author review,
   or unverifiable model identity—recorded in the plan or PR without rewriting
   `docs/model-routing.md`), keep routine work quiet, and preserve red-zone stop rules. Never
   write concrete model names into `AGENTS.md`.
3. Ensure the project's plan or PR template carries the optional `Models` and exemption line.

## 4. Prepare handoffs (when a task is named)

For each separate context, list what it receives: approved criteria, revision/patch, relevant
files, local-only boundaries and check commands. Acceptance-test authors receive no
implementation; reviewers receive the criteria, diff, recorded author model and real check
results before the author's explanation. Concurrent writers need separate worktrees (WK-6).

## Report

- Role, tier, host surface, reviewer pairing and data-boundary table, with reasons and unknowns.
- Files created or updated (`docs/model-routing.md`, root `AGENTS.md` pointer) once agreed, or
  proposed edits awaiting confirmation.
- Optional allowance reserve and fallback plan (`same-tier peer`, `wait`, or `blocked`), plus
  task handoffs when applicable.
- What to record afterwards (`WK-7`, `MS-5`): actual model per role and any per-task exemption in
  the plan/PR, accepted outcome, retries and rework. Mark recommendations as not yet executed.
