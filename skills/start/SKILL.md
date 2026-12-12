---
name: start
description: Set up an empty project with instructions, checks, guardrails, a walking skeleton, CI and decisions before features. Existing code uses adopt; assess diagnoses read-only.
---

# Start a project

Target the project's destination in `framework/levels.md`: a fast Minute-1 harness for personal
prototypes, or Level 2 — Controlled for production or shared work. No commit, push, deploy or
migration without the developer's specific instruction (GR-7). Write to the user in plain
English—never show naked rule IDs; explain protections and choices plainly.

**Resources:** Claude Code `${CLAUDE_PLUGIN_ROOT}/framework/` and
`${CLAUDE_PLUGIN_ROOT}/templates/`; other agents `../../framework/` and `../../templates/`
from this file. Read only sections needed for the current step.

## 1. Establish scope in one confirmation turn

1. Inspect files, branch and dirty work. Existing app code uses `adopt` (Claude Code
   `${CLAUDE_PLUGIN_ROOT}/skills/adopt/SKILL.md`; otherwise `../adopt/SKILL.md`) or `assess`.
   Preserve changes; never auto-reset or stash.
2. Init Git if needed and switch to or create a task branch (GR-3). Do not commit merely to
   enable worktrees.
3. Read `framework/levels.md` (Practices, Scoring, How much a project needs) and the trigger
   table in `framework/modules.md` (load triggered sections only if a module applies).
4. Infer as much as possible from the user's brief (purpose, failure impact, prototype vs.
   production, stack, reviewer, MCP/AI surface, concurrent writers, and single model vs.
   multi-model/local-LLM routing). Present **one** compact proposal with defaults and ask once
   to confirm or adjust. Ask follow-up questions only for high-risk ambiguity (customer/personal
   data, money, external writes, or unclear stack). Sign-in names alone do not trigger Security.
   Mark disposable prototypes in README. Recommend an established typed stack if none is named;
   if nobody can review code, note the gap and advise small red zones.
   If multi-model or local-LLM routing is requested, confirm in that same turn which model/host
   covers each tier (`Strongest`, `Mid`, `Fast`, `Local-only`) and whether any paths must stay
   off cloud providers.

## 2. Select tools and host controls

1. Read `framework/profiles/README.md` and the stack profile if one exists. Without a shipped
   profile, start with a slim Draft `docs/stack-profile.md` (tools, check/fix commands, gaps)
   or copy `_template.md` and expand rule rows as gates are adopted. Agree `MT-2` limits and
   `ST-1` convention (defaulting to the language's standard formatter/linter; record any
   departure).
2. Read the shared host checklist (Claude Code `${CLAUDE_PLUGIN_ROOT}/framework/agents/README.md`,
   otherwise `../../framework/agents/README.md`) and only the selected host profile. Record
   actual version/capabilities only when needed for Level 2+ (`templates/agent-host.md`).
3. For concurrent writers only, follow Claude Code `${CLAUDE_PLUGIN_ROOT}/framework/worktrees.md`,
   otherwise `../../framework/worktrees.md` (WK-6). Work sequentially before a baseline commit.
4. Core scanners and dependency review apply to every project (SE-2, SE-3). If Security
   triggers, agree owner, assets, trust boundaries, abuse cases, versioned requirements and
   deadlines (SE-1, SE-6). Offer `templates/editorconfig` and `templates/gitattributes`. On
   multi-model or budget opt-in, fill `templates/model-routing.md` (`WK-7`) with roles, host
   surfaces, reviewer pairing and allowed providers/local-only data scope; launch no model or
   account probes.

## 3. Build in order (Minute-1 first; harden for Level 2+)

For personal exploratory prototypes, complete the **Minute-1 harness** (steps 1–4 light, plus
skeleton and `GR-1`–`GR-4`, `GR-7`) and defer heavy records, CI and `MT-2` negative-fixture
drills until the work carries forward. For production or Level 2+ targets, build all steps:

1. **Tools and one check (CK-1, CK-6, ST-1, SE-2, SE-3, TS-10, TS-12):** Pin package manager/lock
   file; review dependency sources before installing. Configure formatter/linter (check reports
   without rewriting; separate fix command), type/test runners, and security scans (visible
   failures/skips/freshness). Editor/pre-commit hooks reuse the same config (`CK-6`). Add `MT-2`
   complexity/size/duplication checks and unused-code reports (`MT-3`) for Level 2+ or when ready.
   Wrap everything in one nonzero-propagating check command.
2. **Walking skeleton (SK-1, SK-2, SK-4):** Create one rerunnable fresh-clone bootstrap, a
   running app/endpoint, and one representative E2E test (TS-5) with env-based config. For
   Level 2+ / multi-user apps: declare access on entry points with refusal tests (`AR-1`),
   diagnostic hints (`CK-4`), single write validation (`AR-4`), boundary parsing/encoding
   (`AR-6`), documented public contracts (`MT-1`) and scoped navigation (`IN-4`). For
   Operate, use `operate` (OP-9, OP-10, OP-11); for Security, demonstrate safe defaults (`SE-4`).
3. **Self-contained instructions (IN-1, IN-3 to IN-7, CK-2, GR-6, WK-5):** Merge
   `templates/AGENTS.md` into root `AGENTS.md` with the real check command first, concrete
   repo paths replacing `<... path>` placeholders (omitting unbuilt sections), plain-English
   rules with no naked rule IDs, and line budget enforced. Keep it standalone so the next
   developer needs no external kit; for Level 2+/3 projects wanting local playbooks, export
   standalone `spec`/`review` copies into `.agents/skills/` or `docs/agents/` by stripping
   `${CLAUDE_PLUGIN_ROOT}`, `../../` kit links, sibling skill links and rule IDs and using
   repo-local paths only. Link `CLAUDE.md` / `GEMINI.md` to `@AGENTS.md` as needed, keep
   `IN-5` current behavior in README or `current-behavior.md`, and only if multi-model routing is
   enabled, add a short model-name-free routing pointer in root `AGENTS.md` (follow
   `docs/model-routing.md`, respect allowed providers/local-only paths, run a pre-flight mismatch
   check before spec or review pausing for a per-task exemption without rewriting the map, and
   record models/exemptions in the plan or PR).
4. **Guardrails and CI (GR-1 to GR-5, GR-7, CK-8):** Require task branches, human approval for
   commit/push/deploy/migrate, and isolated test credentials/data (any `GR-1` read-only dev
   exception recorded in `docs/security.md`). Merge authorized host action settings without
   weakening stricter rules. Core needs no completion hook (`GR-8` is opt-in Trial only; load
   Claude Code `${CLAUDE_PLUGIN_ROOT}/framework/agents/completion.md`, otherwise
   `../../framework/agents/completion.md` only if requested—no Stop adapter ships in 0.6/0.7).
   Headless runs state done/check/scope/stop/sign-off and run sandboxed (`GR-5`). Add CI
   running the full check from committed state (`CK-8`) and `templates/pull_request_template.md`.
5. **Records (Level 2+ or when promoted):** Create only needed files from templates: ADR 0001
   (Proposed) + `0000-template.md` for ADR/evidence (`DC-1`–`DC-3`), `docs/risk-zones.md`,
   `docs/maintainability.md` with initial `MS-1` snapshot, `docs/security.md`, changelog
   mechanism (`WK-4`), and `docs/worktrees.md` if concurrent.

## 4. Prove and report

Run bootstrap and the full check; preserve actual output. Exercise failure checks suited to the
target: style check reports without rewriting and fix is idempotent (`ST-1`); test counts/skips
and empty-suite failure (`TS-12`); secret/gitignore isolation (`SE-2`); and for Level 2+,
`AR-1`/`AR-3`/`MT-2` nonzero fixtures with `CK-4` diagnostics, restored cleanly afterwards.
Verify host instruction discovery and safe action refusals.

Report earned level vs. target using `framework/levels.md` Scoring (partial/missing gates block;
unverified CI/host controls stay provisional). Ask before any first commit (e.g., “Project
harness: check, guardrails, walking skeleton”).
