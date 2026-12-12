# Model routing

Which model does which job changes the software, not just the bill. Three reasons:

1. **Capability matched to judgement.** Design, specification and review need the strongest
   model available. Searching the code, running checks and mechanical edits do not. A weak
   model on design gives worse architecture; the strongest model on everything spends the
   allowance before the work that needs it.
2. **Independent review.** A fresh context is always required (RV-2), but a reviewer of the
   same model shares the author's training, so its blind spots are likely to overlap. A
   different model, ideally from a different family, may catch different mistakes. This is
   plausible rather than measured; MS-5 is how a project finds out.
3. **Running out cuts the wrong steps.** When an allowance runs out mid-task, what gets
   skipped is the separate test context, the review and the final check: the steps the rest
   of the framework depends on. Plan so those are never the ones cut.

Routing is the scored Routing [module](modules.md#routing) when multiple development models
or a model budget apply. One model in separate contexts meets every core level; nothing here
is required for single-model repos. The [`route`](../skills/route/SKILL.md) skill recommends
assignments and writes the repository record once agreed; it never launches a model or spends
allowance.

## Roles, tiers and local LLMs

Write routing in roles and capability tiers, never model names: names date within months,
tiers do not. Map tiers to the models and hosts you actually have (including cloud CLIs, IDEs
and local LLMs), and record the actual model used for each role in the plan or PR (WK-7).

| Role | Starting tier | Why |
|---|---|---|
| Design, specification, architecture | Strongest | Ambiguity, trade-offs and constraints are where mistakes are most expensive |
| Review | Strongest, and a different model from the author (different family where available) | Judgement, plus independence |
| Acceptance tests | Strong or mid | Needs to reason from criteria, not from code; check its output types and lints before handover (TS-7) |
| Implementation | Mid, raised for security, concurrency or cross-module work | Most code is routine once criteria and tests exist |
| Search, running checks, mechanical edits, local drafts | Fast or Local-only | Speed, zero marginal cost and local data isolation; deterministic checks govern |

Match each host's real tool surface: a chat-only session cannot verify the check command, and
a smaller local LLM may lack reliable multi-file editing or tool calling. Keep weak or
unverified local models off `Strongest` design and security review, and never treat local-model
output as proof without deterministic checks (CK-3, GR-4). Use a `Local-only` boundary for
code or data that cannot be sent to external providers.

These are starting points. Move a role up a tier when its results show it needs one, and down
when a cheaper tier produces the same accepted outcomes. Use each model's own effort setting
the same way: more for ambiguity and risk, not maximum everywhere. More effort cannot replace
missing requirements or evidence.

## Independent roles

Three contexts, whatever the models: **A** writes acceptance tests from the approved criteria
without seeing an implementation and shows them failing; **B** implements until they pass,
never editing them to fit; **C** reviews the criteria, tests, diff and real check results
before reading B's explanation. A, B and C may be one model in three contexts or three
models. Agreement between models is not correctness: deterministic checks and a human
reviewer (RV-1) still decide.

## Pre-flight checks and exemptions

A routing map only prevents mistakes if ordinary sessions load it and notice a mismatch before
doing the work. Concrete model names stay in `docs/model-routing.md`, while root `AGENTS.md`
carries a short model-name-free pointer so every session sees the duty without embedding model
names in shared rules (WK-7). Checking only at handoff or report time lets a session on the
wrong model, the same model as the author, an unrecorded author, an unverified identity, or a
mismatched observable effort run unchallenged. Because CI cannot inspect which model drives an
interactive chat, pre-flight pauses are an agent instruction rather than a CI gate.

An explicit human exemption covers only that piece of work, is recorded in the plan or PR
alongside the models used, and leaves `docs/model-routing.md` untouched so temporary overrides
do not rewrite policy. Routine work (search, checks, mechanical edits and ordinary
implementation) stays quiet to avoid prompt fatigue; red-zone edits still stop under the
project's risk-zone rules even when the model matches.

## Budgets and data

- Know which allowance or account pays for each role, and keep a reserve for review and the
  final check.
- When an allowance runs out, wait or hand off the work as blocked. Never silently fall back
  to paid API usage, buy credits, or drop to a tier below the role's minimum.
- Send code only to providers allowed to receive it. Access to a model is not permission to
  disclose the project to it.

## Measuring it (MS-5)

Compare routes on comparable tasks: accepted outcomes and defects first, then total cost
including retries, rework and review. Keep each provider's own units; do not convert
messages, credits and tokens into one number. Small samples suggest, they do not prove.

Re-check the tier mapping when models change (MS-3). A route that was right for last
quarter's models may not be right now.
