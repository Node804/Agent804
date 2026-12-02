---
name: adopt
description: Guide incremental adoption on existing code, creating and exercising missing instructions, conventions, checks and protections. Use to begin or continue setup; assess diagnoses read-only and start handles empty projects.
---

# Adopt Agent804 on existing code

Implement one useful increment using the repo's existing layout and conventions. Assessment is
optional; earning a level is not a prerequisite. Write to the user in plain English—never put
rule IDs in chat output (keep IDs only in optional audit records when requested).

**Resources:** Claude Code `${CLAUDE_PLUGIN_ROOT}/framework/` and
`${CLAUDE_PLUGIN_ROOT}/templates/`; otherwise `../../framework/` and `../../templates/`
from this file. Load only the rule rows, `levels.md` destination, `modules.md` triggers and
profile mappings needed for this increment; record unmapped mechanisms Draft.

## 1. Establish and agree one increment

1. Inspect existing instructions, ADRs/decisions, plans/issue links, checks/CI, branch and dirty
   work; preserve changes and use a task branch (GR-3). Empty projects use `start`.
2. Reuse existing conventions, tools and answered questions. Propose defaults for missing
   scope (impact, prototype vs. production, stack/host, reviewer, module triggers) alongside
   one recommended increment—do not ask seven questions one at a time; reserve follow-ups for
   high-risk unknowns.
3. Flag immediate credential/data or destructive-action risks (GR-1, GR-7) without reading
   secrets. Recommend one improvement (benefit, size, files, criteria per TS-1) plus at most
   two optional follow-ups. Stay within agreed scope. Behavior changes use `spec`; standalone
   restructuring uses `refactor` (MT-4).

## 2. Implement using the repo's own structure

Use only the relevant section below:

- **Instructions (IN-1, IN-3, IN-7, CK-2):** inventory where the repo already keeps specs/issues,
  plans, decisions, behavior docs, security and high-risk areas. Update existing `AGENTS.md`
  (or `CONTRIBUTING.md`) using `templates/AGENTS.md` as a property checklist rather than
  forcing template filenames—omit unbuilt sections, replace `<... path>` placeholders with
  real repo paths, put actual check commands first, and use plain-English rules with no
  Agent804 rule IDs. Keep it self-contained so no external kit is needed; link `CLAUDE.md` /
  `GEMINI.md` to `@AGENTS.md` where used. If exporting standalone `spec`/`review` playbooks
  into `.agents/skills/` or `docs/agents/`, inline them cleanly: strip `${CLAUDE_PLUGIN_ROOT}`,
  `../../` kit links, sibling skill links and rule IDs, and plug in the repo's real check and
  doc paths. For host work read Claude Code `${CLAUDE_PLUGIN_ROOT}/framework/agents/README.md`,
  otherwise `../../framework/agents/README.md`, then only the selected host profile.
- **Style (ST-1):** retain a deliberate convention or recommend the language standard; pin
  formatter/linter versions (SE-3). Separate report-only check and fix commands. Show violation
  failure without rewriting, targeted fix, idempotent second fix; restore fixtures. No bulk
  legacy formatting; legacy scope gaps keep ST-1 partial.
- **Check (CK-1, CK-2, TS-10, TS-12):** wrap existing format/lint/type/test/complexity/security
  commands without replacing the build system. Configured checks must propagate failures nonzero,
  never rewrite files, print test discovery/skip counts and fail on unexpected empty discovery.
  An incremental runner missing checks not yet adopted may exit `0` when all configured checks
  pass—so daily CI is not blocked—provided it prints an explicit `UNCOVERED / PENDING:` summary
  (never claim full CK-1 or Level 1 until gaps close; configured security errors/skips still
  fail). Document the command first and match claims to real results (GR-4).
- **Guardrails/CI (GR-1 to GR-4, GR-7, CK-8, RV-1):** merge authorized host settings without
  weakening stricter controls and prove refusals. Build CI around the repo's existing check and
  journey (SK-1, SK-2). Only for opted-in GR-8 load Claude Code
  `${CLAUDE_PLUGIN_ROOT}/framework/agents/completion.md`, otherwise
  `../../framework/agents/completion.md`; no Stop adapter ships in 0.6/0.7.
- **Current behavior (IN-5):** reuse an existing README/area doc or `templates/current-behavior.md`.
  Link it in `AGENTS.md`; cite sources/tests, revision/patch and gaps without inventing deployment.
- **Routing (`WK-7`, `MS-5`) when requested or multi-model/local-LLM work is active:**
  1. Inventory available models, hosts (`Claude Code`, `Codex`, `Grok`, `Gemini`, local LLMs),
     accounts/quotas and data confidentiality boundaries (`docs/security.md` if sensitive; mark
     paths barred from cloud providers). Launch no model or account probes.
  2. Verify each code-writing or reviewing host discovers the repo's self-contained `AGENTS.md`
     and can run the check command (`CK-1`); mark chat-only or weaker local models explicitly
     as `spec/review-only` or `search/draft-only`.
  3. Add `docs/model-routing.md` from `templates/model-routing.md` (or a `## Model routing`
     section in `AGENTS.md`), add a brief routing pointer in `AGENTS.md` and an optional
     `Models (spec / tests / code / review)` line in the PR/plan template.
  4. Prove one cross-model fresh-context handoff (Model A implements, fresh Model B reviews
     criteria + diff + real check output) and record both models without external kit installs.
- **Other gaps & legacy baseline:** use Check rows for MT-1, MT-2, AR-1, AR-3, AR-6, TS-3,
  DC-1 to DC-3. Propose narrow reviewed maintainability baselines where legacy violations exist
  (never waiving failing tests per TS-4 or security findings); create new records only when
  existing repo docs have no home for them.

## 3. Prove, record and resume

Run checks before/after; distinguish fixtures, pre-existing failures, skips and unavailable
services. For new/changed checks, exercise representative nonzero failures showing location,
constraint and fix (CK-4), then show correction passes and restore fixtures. For structural
checks in scope, save available before/after metrics (MS-1) in the existing maintainability
record or `templates/maintainability.md` without expanding a style increment into an audit.

Record the increment in the repo's **existing** plan, tracker or PR notes (WK-2)—create
`docs/agent804-adoption.md` from `templates/adoption.md` only if no tracking home exists or the
owner wants one. Keep downstream files free of Agent804 jargon when preferred. Agree the next
increment (GR-7), use `assess` for a full score, and never commit/push/deploy without instruction.
