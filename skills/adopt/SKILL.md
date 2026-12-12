---
name: adopt
description: Guide adoption on existing code toward the next unearned level (starting with Level 1 — Guided) or a requested increment, setting up and exercising instructions, checks, style, maintainability, security and guardrails. Assess diagnoses read-only; start handles empty projects.
---

# Adopt Agent804 on existing code

Advance the repo to the **next unearned level** (starting with **Level 1 — Guided**) using its
own layout and conventions—or implement one narrower piece if asked. Assessment is optional. Write
to the user in plain English—never put rule IDs in chat output (only in optional audit records).

**Resources:** Claude Code `${CLAUDE_PLUGIN_ROOT}/framework/` and
`${CLAUDE_PLUGIN_ROOT}/templates/`; otherwise `../../framework/` and `../../templates/`
from this file. Read `framework/levels.md` (*Practices behind the level* and *How much a project
needs*), the `framework/modules.md` trigger table, the stack profile (or `profiles/README.md`,
marking unmapped tools Draft), and the `framework/rules.md` rows for this milestone.

## 1. Establish standing, destination and milestone

1. Inspect existing instructions, checks/CI, formatter/linter, complexity/security tools, tests,
   ADRs/plans, branch and dirty work; preserve changes and use a task branch (GR-3). Empty
   projects use `start`.
2. Map met vs. missing gates for the **next unearned level** (at Level 0, every Level 1 practice:
   instructions + line-budget check, style, complexity/size/duplication limits, security scanners,
   isolated tests with counts/empty-suite failure, and one check command also run by CI). Flag
   immediate credential/data or destructive-action risks (GR-1, GR-7) without reading secrets.
3. In **one** compact proposal (follow up only on high-risk unknowns), propose destination/scope
   defaults (impact, prototype vs. production, stack/host, reviewer, module triggers) and
   recommend **completing the next unearned level**—listing each gap closed, files, rough size
   and criteria (TS-1). Offer a smaller step-1 fallback if legacy debt blocks a gate or the user
   wants smaller bites; if the user named one piece, scope to it. Behavior changes use `spec`;
   standalone restructuring uses `refactor` (MT-4).

## 2. Implement agreed protections in the repo's structure

When targeting Level 1 — Guided, implement **all missing Level 1 items** below—do not stop after
only `AGENTS.md` and a bare wrapper unless the user narrowed scope. For Level 2+ or a focused
increment, use the relevant items:

- **Instructions (IN-1, IN-3, IN-7, CK-2):** map existing specs/issues, plans, decisions, behavior
  docs, security and high-risk areas. Update or create `AGENTS.md` (or `CONTRIBUTING.md`) from
  `templates/AGENTS.md` as a checklist—omit unbuilt sections, replace `<... path>` with real paths,
  put the check command first, use plain English without rule IDs, and keep it self-contained.
  Link `CLAUDE.md`/`GEMINI.md` to `@AGENTS.md` where used. Enforce line budgets (`<=200` root,
  `<=150` nested) **in the check command (IN-3)**. Inline exported `spec`/`review` playbooks in
  `.agents/skills/` or `docs/agents/` cleanly (strip `${CLAUDE_PLUGIN_ROOT}`, `../../`, sibling
  links and rule IDs). For host work read Claude Code
  `${CLAUDE_PLUGIN_ROOT}/framework/agents/README.md`, otherwise `../../framework/agents/README.md`,
  then the selected host profile.
- **Style (ST-1, SE-3):** keep a deliberate convention or default to the language standard; pin
  formatter/linter versions in the repo's manifest. Separate report-only check and fix commands.
  Prove violation failure without rewriting, targeted fix and idempotent second fix; restore
  fixtures. No bulk legacy formatting; unscoped legacy code keeps ST-1 partial.
- **Maintainability limits (MT-2):** wire function complexity, file/module size and duplication
  checks into the check command. For legacy violations, propose a narrow reviewed baseline
  (`docs/maintainability.md` or existing doc: findings, reason, reviewer, review condition) so
  new/worsening code fails without bulk cleanup. Never waive failing tests (TS-4) or security.
- **Security scanners (SE-2):** wire secrets, static-analysis and dependency scanners into the
  check and CI. Errors, skips or stale advisories must fail or surface as gaps—never pass clean.
  Exercise a planted fixture per scanner and restore it.
- **One check command & CI (CK-1, CK-2, TS-10, TS-12):** wrap format, lint, type, complexity/size/
  duplication, security, instruction line-budget and isolated test (TS-10) commands without
  replacing the build system. Propagate failures nonzero, never rewrite files, print test
  discovery/skip counts and fail on unexpected empty discovery (TS-12). Wire CI to run this
  **same** command (CK-1). Only when the user defers gates in a partial increment may the runner
  exit `0` with an explicit `UNCOVERED / PENDING:` summary—never claim full CK-1 or Level 1 while
  gaps remain (configured security errors/skips still fail). Match claims to results (GR-4).
- **Guardrails & Level 2 CI/skeleton (GR-1 to GR-4, GR-7, CK-8, RV-1, SK-1, SK-2):** merge
  authorized host action settings without weakening stricter controls and prove refusals. Ensure
  fresh-clone bootstrap (SK-1), a representative E2E test (SK-2) and CI running the check from
  committed state (CK-8). Only for opted-in GR-8 load Claude Code
  `${CLAUDE_PLUGIN_ROOT}/framework/agents/completion.md`, otherwise
  `../../framework/agents/completion.md`; no Stop adapter ships in 0.6/0.7.
- **Current behavior (IN-5):** reuse an existing README/area doc or `templates/current-behavior.md`;
  link from `AGENTS.md`, citing sources/tests, revision/patch and gaps without inventing deployment.
- **Routing (WK-7, MS-5) if multi-model/local-LLM work applies:** inventory models, hosts, roles
  and allowed providers/local-only paths (no probes; budgets optional). Check coding/reviewing
  hosts read `AGENTS.md` and run `CK-1`; limit weak/chat-only hosts. Write `docs/model-routing.md`
  (`templates/model-routing.md`), add a short model-name-free pre-flight spec/review mismatch
  pointer in root `AGENTS.md` and a PR/plan models line, and prove one cross-model handoff.
- **Level 3+ & other gaps:** use Check rows for MT-1, MT-3, AR-1, AR-3, AR-6, TS-3, DC-1 to DC-3;
  create records only when existing repo docs lack a home.

## 3. Prove, record and report what remains

1. **Prove:** run checks before/after; separate fixtures, pre-existing failures, skips and
   unavailable services. Exercise representative nonzero failures per new/changed check showing
   location, constraint and fix (CK-4), show correction passes and restore fixtures. Save
   before/after structural metrics (MS-1) in the maintainability record when in scope.
2. **Record:** update the repo's **existing** plan, tracker or PR notes (WK-2)—create
   `docs/agent804-adoption.md` from `templates/adoption.md` only if no tracking home exists or the
   owner wants one. Keep downstream files free of Agent804 jargon when preferred.
3. **Report (plain English, no rule IDs unless requested):**
   - **Done & proven:** changes made and real check/fixture evidence (distinguishing exercised
     checks from unverified controls like CI runs or branch protection).
   - **Standing vs. destination:** whether all practices for this level are now in place (or still
     incomplete) alongside the project's target level and triggered modules (`assess` gives a
     formal audit score).
   - **Remaining gaps:** every missing, partial or unverified protection still blocking the current
     or next level, plus urgent risks—never stop without stating what else remains.
   - **Next step:** propose the concrete next milestone (finishing remaining blockers or advancing
     to the next level) and ask to confirm (GR-7). Never commit, push, deploy or migrate unasked.
