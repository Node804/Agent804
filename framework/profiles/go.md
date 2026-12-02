# Profile: Go

- **Status:** Reference (drawn from two reference Go projects: a multi-binary server/web app
  and a Windows utility). Items marked † are standard Go ecosystem recommendations not yet
  exercised across both projects; treat them as draft.
- **Applies to:** Go 1.24+ (including `go.mod` `tool` directives or pinned check-runner binaries)

## Baseline

| Concern | Tool | Why |
|---|---|---|
| Module & lock | `go.mod` and `go.sum` (`go mod verify`) | Pinned module checksums; zero external lock tool |
| Formatter | `gofmt -l .` (separate fix: `gofmt -w .`) | One canonical layout; check reports without rewriting |
| Static analysis | `go vet ./...` and `staticcheck ./...` | Catches bugs, dead code and API misuse beyond `go vet` |
| Linter & complexity | `golangci-lint` † or a Go check runner (`go/ast` / `gocyclo` + file-size limits) | Enforces complexity, error-handling and style rules mechanically |
| Test runner | `go test -count=1 -json ./...` (plus `-race` where CGO/platform supports it) | Disables test cache (`-count=1`); JSON output verifies counts and skips |
| Architecture & routes | Custom `go/parser` import-boundary tests and router-walk auth tests | Rejects forbidden layer edges and undeclared HTTP entry points in `go test` |
| Repo & doc checks | Go check binary (`go run ./scripts/check` or `go run ./tools/check`) | One command works identically on Windows, Linux and CI with only Go |
| Security verification | `govulncheck ./...`, `gosec` and `gitleaks` (with `.gitleaks.toml`) | Call-graph vulnerability check, Go SAST and secret scanning |
| Changelog | Unreleased section in `CHANGELOG.md` (or fragments †) | Records user-facing and architectural changes (WK-4) |

## The check command

```bash
go run ./scripts/check
```

Or on Windows-primary repos wrapping PowerShell + Go checks: `pwsh -File scripts/check.ps1`.
Runs in order: protected-branch/cleanliness guard (optional flag), `gofmt -l .`, `go vet ./...`,
`staticcheck ./...`, compile check (`go test -run '^$' ./...`), instruction/file-size/complexity/
architecture checks, security scans (`gitleaks`, `gosec`, `govulncheck`), and `go test -count=1 -json ./...`
through a report parser that prints test counts and fails on zero discovered tests. Add `-race`
in CI or Linux targets where CGO is available.

## Rule mapping

| Rule | Mechanism |
|---|---|
| IN-3, IN-5 | Check runner enforces root/nested `AGENTS.md` line budgets and verifies referenced repo paths |
| ST-1 | `gofmt -l .` fails nonzero on unformatted files without modifying them; a separate `gofmt -w .` (or `fix.ps1`) repairs them idempotently |
| MT-1, MT-2 | Exported symbol doc checks (`revive`/`staticcheck` ST1020–ST1022) †; `gocyclo` / AST cyclomatic ceiling, per-file line limits and duplication checks † in the check runner, with explicit reviewed exceptions |
| MT-3 | `staticcheck` (`U1000`), `go vet`, and `go mod tidy` diff check † identify unused symbols and dependencies; trace reflection/build-tag callers before removing |
| SE-1, SE-6 | `docs/security.md` threat model linked from `SECURITY.md` when Security applies; human owner, deadlines and expiry on risk decisions |
| SE-2 | `gitleaks` (working files + history, `.gitleaks.toml` for safe test fixtures), `gosec` (annotated `#nosec` only with reviewed reason) and `govulncheck ./...` |
| SE-3 | `go mod verify`, committed `go.sum`, pinned `tool` directives in `go.mod` or pinned tool versions in the check runner, and publisher review before `go get` |
| SE-4, SE-5 | Refusal/auth tests in `go test`; constant-time secret checks, parameterized SQL, encrypted secrets at rest and verified runtime defaults |
| CK-1, CK-4, CK-8 | Single Go runner or `check.ps1` invoked identically by CI on clean checkout under branch protection; failure output names file, constraint and fix |
| GR-1 to GR-4, GR-7 | Optional branch guard in runner; committed host settings; direct runner output required before completion claims; human consent only |
| SK-1, SK-2 | `go build ./...` / bootstrap script plus smoke E2E test (`httptest` or real binary + Playwright for web UI) in CI |
| TS-4, TS-7, TS-10, TS-12 | `go test -count=1 -json` parser prints discovered/passed/skipped counts and fails on empty test runs or silenced skips |
| AR-1 to AR-4, AR-6 | Router-walk test verifies every HTTP/CLI entry point declares access (`AR-1`); `go/parser` test enforces `internal/` package DAG (`AR-3`); shared validation/domain helpers in `internal/` (`AR-2`, `AR-4`) |
| WK-6 | Separate git worktrees with isolated temp DB paths, dynamic `:0` test ports and per-checkout check caches |

## Gaps

| Rule | Why | Instead |
|---|---|---|
| Cross-GOOS tests | `go test` executes only for the host OS; Windows-only or Linux-only `*_os.go` files compile/lint cross-OS via `GOOS` loops in `scripts/check`, not runtime tests | Run `GOOS=linux` and `GOOS=windows` static analysis locally; run OS-specific `go test` jobs in CI |
| `-race` on Windows without CGO | `go test -race` requires a C compiler (`gcc`/MinGW), often absent on Windows dev machines | Run `-race` in Linux CI (`ubuntu-latest`) and document CGO requirement locally |
| Duplication across packages | `gofmt`/`staticcheck` do not flag copy-pasted functions across `cmd/` or `internal/` | Add `dupl` / `jscpd` † or review shared logic into `internal/` |

## Skeleton

`start` generates: `go.mod` (pinned toolchain + `tool` directives for `staticcheck` and
`govulncheck` †), `cmd/<app>/main.go`, `internal/` starter package with one runnable health/smoke
path and test, `scripts/check` (or `scripts/check.ps1`), `.github/workflows/ci.yml` running the
same command, `.gitleaks.toml` †, and self-contained `AGENTS.md`.

## Gotchas

- `go test ./...` caches passing test results by default; always pass `-count=1` in the check
  command so flaky or environment-sensitive tests actually run (`TS-10`).
- Running `go test` on packages with no `*_test.go` files exits `0` with `[no test files]`;
  parse `-json` output to enforce non-zero failure on empty discovery (`TS-12`).
- Build tags (`//go:build windows` / `linux`) hide syntax, vet and lint errors on the other OS
  until CI; run `vet`/`staticcheck`/`gosec` across target `GOOS` values in the check runner.
- `govulncheck` needs vulnerability database access; offline runs must report an explicit gap or
  failure (`SE-2`), never silently return clean.
