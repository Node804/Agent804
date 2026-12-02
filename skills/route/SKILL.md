---
name: route
description: Recommend which model, host surface and effort setting should handle each development role (design, acceptance tests, implementation, review, search, local-only) using the models the user actually has, and plan independent handoffs. Use when setting up or updating multi-model or local-LLM routing, when an allowance is running low, or when coordinating separate test, code and review contexts. Recommends only; never launches a model or spends allowance.
---

# Route work to models

Routing is a scored module (`WK-7`) when multiple development models or a spend budget apply;
one model in separate contexts is always enough. Write to the user in plain English—never show
naked rule IDs.

This skill recommends. It does not launch models or agents, change accounts or settings,
probe paid APIs, or send the project to an unapproved provider.

## 1. Find out what is available

- Read `docs/model-routing.md` (or the routing section in `AGENTS.md`) and `docs/security.md`
  for providers allowed to receive code and any local-only/confidential boundaries.
- Ask which models, hosts (`Claude Code`, `Codex`, `Grok`, `Gemini`, local LLMs) and accounts
  the developer has, if unknown. Never ask for credentials; catalogue presence is not access.
- Match host surfaces (`docs/agent-host.md`): a chat-only model cannot run `CK-1`, and a small
  local LLM without reliable multi-file/tool support cannot fill `Strongest` design or review.

## 2. Recommend tiers and boundaries for the task

Map available models to `Strongest`, `Mid`, `Fast` and (where needed) `Local-only`:

| Role | Tier |
|---|---|
| Design, specification, architecture | Strongest |
| Review | Strongest, a different model family from the author where available |
| Acceptance tests | Strong or Mid; pass independent validity checks (TS-7) |
| Implementation | Mid, raised to Strongest for security, concurrency or cross-module work |
| Search, running checks, mechanical edits, local drafts | Fast or Local-only |

Keep rules in the kit tier-based; keep concrete model names in `docs/model-routing.md`. Give
the model, host, effort setting and one-line reason per role. Never send confidential or
local-only paths to external cloud providers. Re-check `AGENTS.md` rules when switching to
newer models (`MS-3`).

Put review on a different model family from the author when one is available, and say so when
it is not. Reserve quota for review and the final check. If an allowance runs out, switch to
an approved same-tier peer, wait, or hand off blocked—never silently skip review, drop below
the role's tier, or fall back to unapproved paid usage.

## 3. Prepare the handoffs

For each separate context, list what it receives: approved criteria, revision/patch, relevant
files, local-only boundaries and check commands. Acceptance-test authors receive no
implementation; reviewers receive the criteria, diff and real check results before the
author's explanation. Concurrent writers need separate worktrees (WK-6).

## Report

- Tier, host surface and data-boundary table, with reasons and anything unknown.
- Allowance reserve and fallback plan (`same-tier peer`, `wait`, or `blocked`).
- Exact handoffs per role.
- What to record afterwards (WK-7, MS-5): actual model per role in the plan/PR, accepted
  outcome, retries and rework. Mark recommendations clearly as not yet executed.
