# Using Agent804 as a developer

Agent804 helps you establish protections around agent work and use them during ordinary
development. You choose the scope, answer project-specific questions and review the result.
The agent can create configuration, checks, tests and documentation; your existing project
and its conventions are the starting point.

You can begin before earning a level. [Levels](levels.md) describe protections demonstrated
by evidence; they are not an entrance requirement. There is no one-time conversion that
makes a repository permanently compliant. Protections need to hold as the code changes.

## Choose a starting point

Only the person setting up, auditing or updating a harness needs Agent804 installed
([README](../README.md#1-install)). Once set up, the repository holds the rules, check
command and any local playbooks so the next developer needs no external kit. Ask for a skill
by name, or use your host's plugin command.

| Situation | Begin with | Result |
|---|---|---|
| Empty or nearly empty project | `start` | A running skeleton and exercised harness, or explicit setup gaps |
| Existing code; you want to understand its position | `assess` | A read-only assessment and one recommended next action |
| Existing code; you want help putting protections in place | `adopt` | Guided setup to the next unearned level (or one chosen piece), with remaining gaps and a resume point |
| Already working with the harness | `spec` or `refactor` | A change sized to the task, with verification and review |
| Agreed work spans several changes | `plan` (Trial) | Verifiable increments, dependencies, integration checkpoints and a resume point |

`assess` does not install anything. `adopt` can use its findings, but a full assessment is
not required to begin. For a baseline first, run `assess`, then use `adopt` to act on its
findings. Assessment also provides a later check-up. If you already know the missing piece,
name it directly.

The agent selects protections from the project's actual needs and explains consequential
choices in plain language. You need not learn rule IDs, tools or the module taxonomy first.
Levels are available to understand progress; you do not need to study the ladder to begin.

## Starting a new project

Try: **“Use start to set up this project. It is an internal scheduling tool.”**

`start` infers what it can from your brief, proposes one defaults bundle (target, stack tools,
check command, guardrails) and asks once to confirm or adjust—asking follow-ups only for
high-risk unknowns such as customer data or external writes. You remain responsible for product
choices and for having someone able to review the code.

For personal exploratory prototypes, `start` builds a fast Minute-1 harness (branch,
secret guardrails, thin `AGENTS.md`, one check command and a running skeleton) and defers
heavy governance files until the work carries forward. Production and higher-impact targets
start at Level 2 — Controlled; unexercised review or host controls remain explicit gaps.

Review the commands and evidence before accepting setup. Bootstrap and local checks should
be reproducible; a CI file alone does not show a successful CI run. Once setup is ready,
ask for `spec` and describe a small first feature, as in the daily workflow below. Installing the kit and
setting up a project do not give the agent permission to commit, deploy or access production.

## Bringing an existing codebase into alignment

Try: **“Use adopt on this existing project. I'm new to this and don't know which protections
are missing. Inspect what's here and help me reach Level 1 — Guided.”**

If you want only one piece today, be specific: **“Use adopt on this repository. Help me create
the missing check command; keep the existing tools and limit today's work to that setup.”**

The adoption workflow starts with what already works. Existing instructions, formatter
configuration, test runners, plans, ADRs and CI satisfy the framework when they meet the
properties; their filenames do not need to change, and unused templates stay out of the repo.
It maps `AGENTS.md` to your real directories with plain-English rules rather than Agent804
rule IDs or phantom links.

By default, `adopt` targets the **next unearned level** (starting with Level 1 — Guided:
self-contained instructions with enforced line budgets, style, complexity/size/duplication
limits, security scanners, test reporting and one check command also run by CI) rather than
stopping at Level 0 with a bare wrapper. If heavy legacy debt blocks a gate—or you prefer
smaller steps—you can agree a partial increment and let the runner exit zero while printing
explicit `UNCOVERED / PENDING` lines for deferred checks so daily CI keeps running. Either
way, `adopt` ends by reporting what was proven, every remaining blocker for the current or
next level, and the concrete next milestone toward your destination.

For a project missing style guidance and a check command, a possible sequence is:

| Increment | Questions you settle | What the agent creates or proves |
|---|---|---|
| Establish style | Keep an existing convention or use the language standard? Which languages are maintained? | Project-owned guidance/configuration, compatible formatter/linter, report and fix commands, evidence that checking does not rewrite files |
| Establish the check | Which commands already work, and what cannot run yet? | One runner around available checks, failure propagation, test counts and honest missing-scope reporting |
| Connect the controls | Which host and CI do you use? Who reviews? | Project integration and safe exercises; unavailable host controls remain gaps |
| Apply it to real work | What small feature or bug is next? | Criteria, focused tests, implementation and review using the new protections |

This order is illustrative. A missing test runner may need attention first; an exposed
credential may need an immediate response. A formatter migration across the repository is
a separate decision, not a side effect of adopting a convention.

Existing failures do not disappear. An initial runner can be useful while reporting missing
checks and an incomplete result. Do not read that as a green full check or Level 1. Narrow,
reviewed maintainability baselines can preserve specific legacy findings while preventing
new or worsening ones; they cannot excuse test failures or accept security exposure.

At the end, record the step in your existing plan or tracker—or `docs/agent804-adoption.md`
if none exists. Keep it to decisions made, changes, evidence, remaining limits and where to
resume, rather than a second issue tracker. Next time, say **“Continue adopt from the project
record, with one more small increment.”**

Run `assess` when a broader view or an updated level would help. Its first recommendation
should explain one bounded next action; optional follow-ups are possibilities, not a demand
to fix the whole codebase. Urgent risks remain explicit. The full findings preserve evidence
without automatically becoming an implementation backlog.

## Daily development

The normal entry point is the affected area's [current behavior description](current-behavior.md),
which can be an existing README section or contract guide. It answers what the area does
without a tour of past changes. History explains how it got there; applicable decisions
still constrain changes. Adoption can establish one area at a time from inspected sources.

Daily work runs from the repository's own `AGENTS.md` and check command—no external kit is
needed on every workstation. If the maintainer adds Agent804 skills (or copies standalone
playbooks into `.agents/skills/` or `docs/agents/`), ask by name or use the host command
(`/agent804:spec` on Claude Code). Project instructions guide the change loop directly:
size the work, agree criteria, write failing tests in a separate context, build, update the
current-behavior guide and review in a fresh context.

| Work | Your part | Agent work and evidence |
|---|---|---|
| Feature or bug fix | Ask for `spec`. Describe the outcome; agree criteria before implementation | `spec` sizes the change; acceptance tests come from a separate context and show the intended failure before implementation |
| Larger delivery | Ask for `plan` once the criteria are agreed | `plan` maps criteria to ordered increments, shared contracts and combined verification |
| Implementation | Resolve real uncertainties; keep the agreed outcome stable | Build from criteria and tests; preserve existing behavior; run relevant checks and record results |
| Refactoring | Ask for `refactor`. Agree the maintenance problem and preserved behavior | `refactor` traces consumers, captures a baseline and proves the exercised preservation scope |
| Review | Ask for `review` in a fresh chat, then read the change before merge | `review` checks criteria, evidence and risk; findings are resolved or reported |

A small bug might begin: **“Use spec. Fix the duplicate reminder. Agree a focused regression
case, keep the change local, and show it failing before the fix.”** A large feature needs more
questions and a written spec. A typo still goes through `spec`; the small path stays one or
two criteria and skips the interview. Acceptance-test independence can use one model in
separate contexts; multiple models are optional.

For a larger request, `spec` helps uncover missing requirements: current users and behaviour,
desired outcomes, constraints and consequential assumptions. Interaction changes include the
relevant journey, errors, refusal, recovery and accessibility needs. Existing answers and design
conventions keep the interview focused. Proposed assumptions remain visible until resolved.

Try: **“Use spec to clarify this request, then plan it as verifiable increments. Start with
one complete journey and show where the increments must be checked together.”** The Trial
`plan` skill extends the existing plan or tracker with criterion mappings, dependencies and
handoffs. A blocked prerequisite stays blocked; separate passing increments do not prove the
combined feature. [Planning rationale and limits](planning.md) explain the scope. Staffing
and release governance stay in your existing process; proposed parallel work starts no workers.

When changing contexts, name the skill again. A new chat does not keep `spec` loaded. Pass
the criteria, files/revision or patch, failing tests and actual results. A red acceptance-test
handoff is expected. Feature completion needs passing checks;
a summary saying tests ran is not execution evidence. A failing legacy check is reported,
not hidden or silently excluded to let the task finish.

After the check is green, update that area's maintained description with verified outcomes,
source/test links and evidence scope. Proposed changes remain in the spec/plan. Then ask for
`review`. You read the behavior, the diff and that page; agent review and green checks support
that judgment. Repository checks do not prove what is deployed; known differences and
unverified areas remain explicit.
Ask explicitly when you want a commit or push. Deployment, migrations and live settings have
their own authorization; agreeing to a feature does not authorize them automatically.

If adoption is still in progress, ordinary work can continue under the protections already
established and the developer's chosen risk limits. Missing protections and failed checks
remain visible; completing a feature does not make adoption complete.

## Keeping the protections useful

Checks teach at the point of failure: a useful diagnostic identifies the offending location,
explains the constraint and suggests a correction that fits the project's architecture.
For example, a forbidden dependency should name the permitted public interface, rather than
merely print an architecture rule ID. Setup exercises these failures and their corrections.

Setup also retains structural reports from the checks being installed: complexity, file sizes,
duplication and boundary exceptions where available. Bounded adoption collects only relevant
reports, without adding an audit to an unrelated increment. These are observations, not approved
exceptions. One snapshot establishes a baseline; later comparable reports can reveal drift.
You need not configure a dashboard or learn a measurement programme before getting protection.
The outcome is whether someone unfamiliar with the code can locate, change and verify its
behavior. Metrics help investigate that outcome; smaller numbers alone do not establish it.

A recurring agent mistake is a candidate for `sensor`: turn a known failure into a check
that explains the fix. `garden` reviews drift and proposes scoped repairs. `measure` reports
whether the work holds using available evidence, without inventing missing metrics.

Choose a cadence appropriate to the project. Use `adopt` for the next missing protection,
`garden` for established guidance that has drifted, and `assess` to reconsider overall
position. Target satisfaction is a useful stopping point; further levels are optional when
the project's requirements do not demand them.

These journeys and `adopt` are new in 0.5. Fixture checks and scenario reviews establish
limited evidence only. Real-project adoption trials and reassessment remain pending.
The discovery and increment-planning extensions in 0.6 also await real-project trials.
Prevention diagnostics, early structural snapshots and unfamiliar-maintainer trials are also
untrialled workflow refinements; they do not change scoring or establish field effectiveness.
