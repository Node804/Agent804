# Stack profiles

`rules.md` says what must be true; a profile says how one stack makes it true. `start` and
`sensor` read the profile for the project's stack; `assess` uses it to know where to look.
Agent-host setup (instructions, skills, hooks) is separate: see [agents](../agents/README.md).

A profile is one file, `<stack>.md`, copied from `_template.md`. It has:

1. **Baseline**: the tools a new project gets (package manager, formatter, linter, type checker,
   test runner, architecture checker, task runner), with one line each on why.
2. **The check command**, in the order the steps run.
3. **Rule mapping**: for each rule that needs a mechanism, how this stack enforces it. A rule the
   stack cannot enforce is listed under **Gaps** with what to do instead. Never drop it silently.
4. **Skeleton**: what `start` generates for a walking skeleton, including safe defaults,
   an allowed and a refused request, and who owns security findings.
5. **Gotchas**: things in this stack that pass every check and still break.

Rules that are pure process (decisions, review, measurement) need no mapping.

## What exists

| Profile | Status |
|---|---|
| [Django](django.md) | Reference: run on reference Python/Django projects. Mappings marked † have not run yet |
| [Go](go.md) | Reference: drawn from two reference Go projects. Mappings marked † are draft additions |
| [WPF (.NET on Windows)](wpf.md) | Reference: drawn from two reference WPF/.NET projects. Mappings marked † are draft additions |

Full profiles are added to this kit only after real-project use: bootstrap, check and CI
working, a refused request shown to fail safely, and the gaps written down in
[validation](../validation.md) and the README status. A profile written ahead of time guesses
at versions and goes stale. For any other stack, `start` writes a slim Draft
`docs/stack-profile.md` first (tools, check/fix commands, gaps) or copies `_template.md`
against the real project and its real versions, expanding rule rows as gates are adopted. It
stays **Draft** until it has run.

## Ecosystem starter defaults (unexercised)

When no full profile exists yet, `start` may propose standard tools from this table as a
starting bundle and verify exact versions against the target repo (keep `docs/stack-profile.md`
marked **Draft** until exercised):

| Stack | Lock / manager | Format & lint | Type / compiler & test | Security & boundaries |
|---|---|---|---|---|
| **TypeScript / Node** | `pnpm` / `npm` (`pnpm-lock.yaml` / `package-lock.json`) | `eslint` + `prettier --check` | `tsc --noEmit`, `vitest` / `playwright` | `npm audit` / `pnpm audit`, `dependency-cruiser` |
| **Rust** | `cargo` (`Cargo.lock`) | `cargo fmt --check`, `cargo clippy -- -D warnings` | `cargo check`, `cargo test` | `cargo audit` / `cargo deny`, workspace crate boundaries |
| **PHP / Laravel** | `composer` (`composer.lock`) | `laravel/pint --test` (PSR-12), `phpstan` / `larastan` | `php artisan test` / `pest` | `composer audit`, middleware auth & validation |
| **Python (non-Django)** | `uv` (`uv.lock`) | `ruff format --check`, `ruff check` (`E,F,I,B,UP,S,C90`) | `mypy` / `pyright`, `pytest` | `pip-audit`, `gitleaks`, `import-linter` |

## What a new profile maps

Use this table when filling in `_template.md`. Each row needs a mechanism or a listed gap.

| Rules | Mechanism to set up and exercise |
|---|---|
| IN-1, IN-3 to IN-5, CK-2 | Agent instructions, plus checks for line budgets, paths and links |
| CK-1, CK-4, CK-6, CK-8 | One check command with useful messages, editor or pre-commit feedback, CI from committed state, merge protection |
| ST-1 | The language's standard style through its usual formatter and linter, configured and pinned, run by the check without rewriting files |
| RV-1 | How a person's review before merge is required and recorded |
| GR-1 to GR-4, GR-7 | Test credentials and data, a task branch per change, human approval for commit/push/deploy, current check commands/state/results supporting truthful completion claims, and instructions that only a person approves |
| GR-8 (opt-in Trial only) | Independently supported project integration with runtime/lifecycle evidence; no adapter ships in 0.6 |
| GR-5, GR-6 | Sandboxed unattended runs; data scripts dry-run by default |
| MT-1 to MT-3 | Interface documentation checks, complexity, file-size and duplication limits, unused-code reports |
| TS-1 to TS-12 | See [testing](../testing.md): separate acceptance tests, red then green, isolated test data, real integration boundaries, full test discovery |
| WK-4, WK-6 | Changelog check; a database, port and storage per checkout |
| SE-2, SE-3; SE-1, SE-4 to SE-6 when Security applies | Secret, code and dependency scanners in the check; reviewed dependency sources; module-specific threats, safe defaults, abuse tests and owned findings |
| AR-1 to AR-4, AR-6 | Access declared on every entry point, authoritative rules, validated writes, import boundaries, input parsing and destination-safe output |
| OP-1 to OP-11 | When the project builds an MCP server, agent API, or embedded model feature: one contract, a designed tool list, narrowed credentials, attribution, safe retries, tokens issued for this server, bounded outside load |

Mixed stacks combine their mechanisms under one check. A profile grants no install,
production or deployment authority.
