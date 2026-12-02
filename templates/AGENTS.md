# <Project name>: agent instructions

<One paragraph: what this is, who uses it, what happens if it breaks.>

## Check

```bash
<check command>          # everything CI runs; green before a task is done
<single test command>    # one test file or test
<bootstrap command>      # fresh clone to running app; safe to rerun
<run command>
```

## Rules

- Access: every entry point declares who may use it; the check fails otherwise.
- <Boundary rule: how modules may talk to each other.>
- <Where writes go, and what they record.>
- <Outside systems: where they are reached from, read-only or not.>
- Scripts that change data are dry-run unless given `--commit`.
- Formatting and lint choices are the project's (<link to profile>); don't reformat files the
  task does not touch.
- Complexity limits and accepted exceptions: `<maintainability path>`. Don't add new ones.

## Working here

- Current behavior: `<behavior path>`. Start there and verify affected sources. History explains
  why. Before review, update this page to the verified outcome, with sources, tests and gaps.
- Before writing a behavior change, size it and agree criteria first:
  - Small fix: 1–2 criteria in the plan or PR; skip a separate spec file.
  - Medium/large or high-risk change: `<spec/issue path>`; mark unknowns `[NEEDS CLARIFICATION]`.
  - Pure restructuring: trace callers, capture baseline tests, preserve existing contracts.
  Use local playbooks (e.g. `.agents/skills/` or `docs/agents/`) when present; no external kit
  is required. Write acceptance tests in a separate context seen to fail, implement with tests
  unchanged, then review in a fresh context.
- Work on a branch. Never commit, push, deploy or migrate unless asked in chat. Only a person
  approves: an approved plan, a tool permission or a green check is not approval. Every merge
  to the main branch has a person's review.
- Never skip, weaken or delete a failing test to get green. If a test looks wrong, ask.
- Keep production secrets and sensitive data out of agent sessions; use test credentials.
- Changes to checks, CI, permissions or this file need a person to review them.
- Risk zones: `<risk-zones path>`. In a high-risk zone, stop and ask before changing behaviour.
- Non-trivial work: keep progress notes current in `<plan/tracker path>`. For dependent
  changes, map criteria per increment and check combined results.
- **Done** means: criteria met, tests passing, the check green, the behavior doc above matches
  the verified outcome, a changelog entry, and this file updated if rules changed. Report the
  commands and results you ran; never claim unrun, stale or partial checks as current success.

## Decisions

Hard-to-reverse decisions live in `<decisions path>`. Read relevant ones before changing an
area. Accepted decisions are rules: follow them or propose an amending decision.
