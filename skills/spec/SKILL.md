---
name: spec
description: Discover missing requirements and interaction outcomes, then agree acceptance criteria sized to the change before code. Use for a feature, behaviour change or bug fix; larger work can pass to plan for verifiable increments before independent test writing.
---

# Specify a change

Agree observable behavior before code; acceptance authors work separately from implementation
(TS-1, TS-3). Scale the records to the change. Write to the user in plain English—never show
naked rule IDs.

**Templates:** Claude Code `${CLAUDE_PLUGIN_ROOT}/templates/`; other agents `../../templates/`
from this file. Load only the template needed at the chosen size, not the full framework.

## Pre-flight routing check (multi-model repos only)

Skip this check when no `docs/model-routing.md` exists (single-model separate contexts stay
sufficient). When `docs/model-routing.md` exists, before interviewing or drafting check your
active model/host—and effort setting only if directly observable in runtime context (never guess
hidden identity or effort)—against the design/specification role (`WK-7`). Pause with a short
note if your active model is outside that role, your model/host cannot be verified (report
unknown), or observable effort mismatches: name your active model/host (or unknown), the
specification role and the assigned model(s)/effort, ask whether to continue here or move the
work, and wait for explicit human consent (GR-7). An explicit exemption covers this piece of
work only, is recorded in the plan or PR alongside actual models used, and never edits or
rewrites `docs/model-routing.md`. Routine work stays quiet; red-zone stop rules still apply even
when the model matches. Never launch another model/host, change accounts/settings, ask for
credentials, probe paid APIs or send code to an unapproved provider.

## 1. Establish the baseline and size

Read affected current behavior and verify relevant code/config/tests (IN-5). Reuse README/
contracts; if missing, establish only needed scope, optionally using `current-behavior.md`.
Keep unknowns/defects explicit, intended contracts intact and deployment unclaimed.
Read applicable quality scenarios, ADRs, risk zones, security and debt records; update
affected threats in the security record (SE-1). Follow
Accepted decisions; a new hard-to-reverse choice requires a Proposed ADR through `decide`
and resolution before dependent work. Do not silently re-decide it.

| Size | Scope | Record |
|---|---|---|
| Small | Clear fix, label, field, one query | One or two criteria in plan/PR; no spec file or extra discovery artifact |
| Medium | One screen/endpoint/rule/module | Short interview and `docs/specs/<name>.md` from template |
| Large | Several modules, new concept/data model or red zone | Full interview, scenarios/refusals and an ADR for hard-to-reverse choices |

A red-zone change is never small. Ask when size is uncertain. Pure restructuring uses
`refactor`: Claude Code `${CLAUDE_PLUGIN_ROOT}/skills/refactor/SKILL.md`; otherwise
`../refactor/SKILL.md` from here.

## 2. Discover missing requirements (medium/large)

Reuse facts and answers already supplied; **propose first, clarify exceptions**. When the
request and existing code/contracts (`IN-5`) make the outcome clear, immediately draft the
proposed observable criteria, edge/error/refusal outcomes and assumptions in one turn for the
developer to confirm or edit, rather than interviewing question by question.

Only pause for discovery when consequential unknowns remain (who needs it, out-of-scope
actions, preserved behavior, permissions, empty/loading/error/recovery states, accessibility
or constraints that change the design). Group related unknowns in one short list with a
suggested default each; cite factual sources and separate assumptions from agreed choices.
A sketch is a proposal, not agreement. Mark unresolved answers `[NEEDS CLARIFICATION]` (TS-6)
and resolve all marks before planning.

## 3. Agree criteria

- Compare baseline: added, changed, removed and preserved behavior; one sentence can suffice
  for small work. Proposals stay in the change record until delivered.
- State observable outcomes, never implementation. Each criterion gets at least one test;
  include relevant refusal/access boundaries, failures and effects. Cite applicable quality
  scenarios. Security changes include abuse/bypass tests (SE-5); explain any no-impact judgment.
- MCP/agent APIs and embedded models declare effect, forbidden results and output that cannot
  approve/publish (OP-9, OP-10); use `operate` for that surface.
- Show criteria to the developer and retain their agreement in their own words (GR-7).
  Material changes return for agreement; an agent-written status cannot supply it.

## 4. Plan and hand off

Inspect consumers/contracts and debt relevant to the change; repay in scope, schedule or
leave with a reason. A new shortcut needs the person's agreement. Keep reasons/evidence
traceable; an unread summary or search miss is not complete coverage.
Medium/large work uses the existing plan or `docs/plans/<name>.md` (WK-2); separate structural
and behavior steps. For dependent changes/handoffs use `plan`: Claude Code
`${CLAUDE_PLUGIN_ROOT}/skills/plan/SKILL.md`; otherwise `../plan/SKILL.md`. Reuse agreed records.

- **Independent tests first (TS-3):** a separate session/subagent derives tests from agreed
  criteria and existing contracts, without new implementation. Run them before implementation
  and retain intended red output (TS-2, TS-9). Validity checks pass first (TS-7): a specific
  planned missing-interface compiler diagnostic may be expected red; unrelated syntax,
  dependencies, fixture or environment errors are not. Already-passing behavior stays reported
  as passing. A red handoff completes the test stage, not the feature.
- **Exact handoff:** criteria, tests, revision/patch and actual commands/results, not a summary
  saying tests ran. Fresh implementation context receives these (WK-3); supporting unit tests
  are allowed. Never edit acceptance tests to fit code; suspected wrong expectations return to
  the developer (TS-4). After green, refactor where useful or note none needed; update public
  contracts (MT-1), retire replaced paths (MT-3) and respect limits (MT-2).
- **Optional coordination:** if `docs/model-routing.md` exists, name the target tier/model for
  tests, implementation and review in each handoff, flag any local-only paths, and record the
  actual model per role and any per-task exemption in the plan or PR (WK-7); one model in
  separate contexts is always enough. Concurrent writers need separate checkout/resources and
  exact patch/commit handoffs (WK-6); uncommitted files do not appear in another worktree.
  Neither plan nor skill launches sessions or grants commit authority.
- **Evidence back up (`decide`):** once tests pass, mark the spec Built and update evidence for
  exercised ADRs/scenarios with actual scope/results. Accepted ADR text/status stays frozen;
  later evidence goes in its linked record and scenario “Now” records exercised outcomes.
- **Reconcile current behavior (IN-5):** update its existing home with verified outcomes,
  source/test links, revision/patch and limits. Partial delivery names implemented scope;
  pending work stays proposed. Preserve historical records and never infer deployment.

Report size/reason, criteria, open questions and next session. Small work needs no framework
table, host recipe, planning skill or new artifact unless its actual risk/dependencies require it.
