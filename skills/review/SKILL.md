---
name: review
description: Review a change (uncommitted work, a branch or a pull request) in a fresh context, working back from its acceptance criteria and the project's rules, with depth set by risk zone. Reports findings only, never edits. Use before a merge or when the user asks for a review.
---

# Review a change

A second look from a context that did not write the code (RV-2), aimed where damage is likely
(RV-3). Report only: never edit, commit or push. Run this in a fresh session or subagent, not
in the one that wrote the change. If you inherited the author's conversation or conclusions,
say so in the report: it limits the review. Write to the user in plain English—never show naked
rule IDs.

## Pre-flight routing check (multi-model repos only)

Skip this check when no `docs/model-routing.md` exists (single-model separate contexts stay
sufficient). When `docs/model-routing.md` exists, before performing the review check the
recorded author model (from the plan, PR or handoff) and your active model/host—plus effort only
when directly observable in runtime context (never guess hidden identity or effort)—against the
review role and pairing rules (`WK-7`). Pause before reviewing if any of these holds: (a) your
active model is outside the allowed reviewer role/pairing for the recorded author, (b) your
active model is the same model that wrote the implementation, (c) the author model was never
recorded (including small pre-PR changes with no plan file yet, so the developer can name the
author or exempt in one reply without needing a plan file), (d) your active model/host cannot be
verified from runtime context (report unknown), or (e) your observable effort does not match the
recorded requirement. Stop with a short note naming your active model/host (or unknown), the
review role, the recorded author (or unrecorded) and the assigned reviewer(s)/effort; ask
whether to continue or move the work, and wait for explicit human consent (GR-7). An explicit
exemption applies only to this review, is recorded in the plan or PR alongside actual models
used, and never edits or rewrites `docs/model-routing.md`. Never launch another model/host,
change accounts/settings, ask for credentials, probe paid APIs or send code to an unapproved
provider.

## Steps

1. **Get the change**: the diff against the base branch, plus uncommitted and untracked files,
   or the pull request or paths given. Note the revision you reviewed.
2. **Get the intent**: the spec in `docs/specs/` or the PR description. If there are no
   acceptance criteria, say so first: the review can only check rules, not correctness.
3. **Get the zones** from `docs/risk-zones.md`. Spend most of the effort on red, then yellow.
4. **Read the rules**: the root `AGENTS.md`, the `AGENTS.md` of every directory touched, and
   where they exist `docs/maintainability.md` and `docs/security.md`.
5. **Run the check** if it only reads and tests. Use its real result; never the author's report
   of it.
6. **Check, in this order**:
   - **Criteria**: each acceptance criterion has a test, and the code does what it says. Look
     for refusal paths (the user without access, bad input, the outside system down).
   - **Tests** (TS-2, TS-4, TS-7 to TS-12): changed behaviour has a test that failed before
     the change; assertions are independent of the code; any edited acceptance test has a
     reason; the boundary is real where it matters; retries, skips and quarantines are
     reported, not hidden.
   - **Scope**: features nobody asked for; changes outside the plan.
   - **Current description** (IN-5): the maintained README/area contract reflects delivered
     behavior, with source/test references and verification scope. Pending work is not
     presented as implemented, and local results are not deployment evidence. Compare with
     code and tests; a historical feature spec or Accepted ADR alone is not current state.
   - **Rules**: each rule in `AGENTS.md` that the change could break.
   - **Maintainability**: public contracts documented and non-obvious logic explained (MT-1);
     complexity, file-size and duplication limits and new exceptions (MT-2); business rules kept in one place (AR-2); boundaries and cycles (AR-3); writes validated in one place (AR-4);
     an existing capability reused before a new one or a new dependency (SK-3); retired paths
     removed (MT-3). Moving a violation does not make it new or make it go away. "No refactor
     needed" is a valid result. For a restructuring, check the stated problem, the preserved
     contracts and the before/after test results; flag hidden behaviour changes.
   - **Security**: object and tenant access, input parsed and output encoded (AR-6), what agent tools can do,
     abuse paths tested (SE-5), dependencies from intended sources (SE-3). A weakened security
     check, test or approval policy without a person's review is a finding (GR-2).
   - **AI-facing surface**, when the change adds or alters an MCP tool, agent API, or embedded
     model feature: one action declaration (OP-1), a designed list rather than a wrapper per
     function, bounded secret-free results, a server-enforced effect (OP-9), tokens issued for
     this server (OP-11), and model output that cannot approve or publish (OP-10). A protocol
     library is not that design.
   - **Agreement** (GR-7): the person agreed to the criteria this change meets, and material
     changes since then were shown to them again.
   - **Debt**: a new shortcut was agreed by a person; a debt ticket never waives a failed check
     or an unmet criterion.
   - **Style** (ST-1): unexplained formatter config changes, broad exclusions, and
     reformatting of files the change did not need to touch.
   - **Red zones**: every line.
7. **Confirm each finding** by reading the code around it, with its callers and configuration.
   Drop anything you cannot confirm, and findings about impossible cases (RV-5).

Skip layout the formatter owns. Naming, interface clarity and documentation remain reviewable.
Do not judge maintainability from comment counts or file size alone.

## Report

Findings, most serious first: `path:line`, what breaks, who sees what (a concrete failure, not
"could be an issue"), and which criterion or rule it breaks. Then:
- criteria with no test;
- a mistake that will recur, with the check that would prevent it (hand it to `sensor`);
- what you could not check, and why;
- what still needs a person: this review is not the human review before merge (RV-1), and it
  never approves a deployment;
- reviewer model/host (or unknown), recorded author model (or unrecorded), any per-task routing
  exemption, and whether reviewer differs from author when multi-model routing applies (`WK-7`;
  cross-model agreement is not human approval);
- one line listing what was checked and found clean.

If nothing survives verification, say so plainly.
