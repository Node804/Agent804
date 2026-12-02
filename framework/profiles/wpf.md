# Profile: WPF (.NET on Windows)

- **Status:** Reference (drawn from two reference .NET / WPF Windows applications). Items marked
  † are standard .NET ecosystem recommendations not yet exercised across both projects; treat
  them as draft.
- **Applies to:** .NET 8 / 10+ SDK (`net8.0-windows` / `net10.0-windows`), C#, WPF (`<UseWPF>true</UseWPF>`)

## Baseline

| Concern | Tool | Why |
|---|---|---|
| SDK & packages | `global.json` †, `.csproj`, `Directory.Build.props`, `packages.lock.json` † | Pins SDK and restores exact package hashes (`--locked-mode`) |
| Formatter & style | `.editorconfig` + `dotnet format --verify-no-changes` † (or style check script) | Enforces C# formatting/whitespace without rewriting during checks |
| Compiler & analyzers | `<Nullable>enable</Nullable>`, `<TreatWarningsAsErrors>true</TreatWarningsAsErrors>`, `<EnableNETAnalyzers>true</EnableNETAnalyzers>`, `<AnalysisLevel>latest</AnalysisLevel>` | Turns nullability, code-style and analyzer findings into build failures |
| Test runner | `dotnet test` (xUnit/NUnit/MSTest) over Core/Domain/ViewModel projects + TRX/output parser | Isolates testable logic from the WPF message loop; counts discovered tests |
| Architecture checker | `NetArchTest` † or layered `.csproj` project references (`Domain` <- `Application` <- `Infrastructure`/UI) | Compiler rejects circular or upward layer dependencies (`AR-3`) |
| Complexity & size | Roslyn `CA1502`/`CA1505`/`CA1506` † + check-script file-size gate † | Built-in maintainability metrics without an extra external runtime |
| Security verification | `dotnet list package --vulnerable --include-transitive` †, Roslyn security rules, `gitleaks` † | Checks NuGet advisories, C# patterns and working-tree secrets |
| Task runner | `pwsh -NoProfile -File scripts/check.ps1` | Single native entry point on Windows; wraps build, style, tests and gaps |

## The check command

```powershell
pwsh -NoProfile -File scripts/check.ps1
```

Isolates `DOTNET_CLI_HOME` to a git-ignored `.dotnet-home` folder inside the checkout, then
runs in order: formatting/style verification (read-only), `dotnet build -c Release` (with
analyzers + warnings-as-errors), `dotnet test --no-build -c Release` with discovery/skip count
reporting, dependency vulnerability audit, packaging XML/JSON validation (where installers exist),
and exits nonzero on any failure or blocking coverage gap.

## Rule mapping

| Rule | Mechanism |
|---|---|
| IN-3, IN-5 | Check script enforces `AGENTS.md` line budgets † and verifies referenced docs/paths |
| ST-1 | `.editorconfig` + `dotnet format --verify-no-changes` † (or non-rewriting C# style script); separate `dotnet format` fix command |
| MT-1, MT-2 | XML doc comments (`CS1591` †) for public SDK/Domain APIs; Roslyn `CA1502`/`CA1506` † + line-limit script; `<TreatWarningsAsErrors>true</TreatWarningsAsErrors>` |
| MT-3 | `IDE0005` / `CS8019` unused usings and dead-member analyzers; check XAML bindings and DI registrations before deleting |
| SE-1, SE-6 | `docs/security.md` threat model for local API, credentials, file paths or network calls; human owner and expiry on exceptions |
| SE-2 | `dotnet list package --vulnerable --include-transitive` † (fail on tool/network error), `gitleaks` † and targeted dependency/transport audits |
| SE-3 | Enable `<RestorePackagesWithLockFile>true</RestorePackagesWithLockFile>` and `dotnet restore --locked-mode` †; review NuGet publishers before install |
| SE-4, SE-5 | Safe path/network boundary checks, least-privilege local service/installer permissions, and negative/refusal unit tests |
| CK-1, CK-4, CK-8 | `scripts/check.ps1` mirrored in `windows-latest` CI under branch protection; compiler/analyzer diagnostics cite file, rule ID and fix |
| GR-1 to GR-4, GR-7 | Test credentials/fixtures only (never live host keys or user profiles); human approves commits, installs, signing and UAC/admin actions |
| SK-1, SK-2 | `dotnet build` + headless ViewModel/Application smoke journey in tests; explicit gap where live UI/driver run is required |
| TS-4, TS-7, TS-10, TS-12 | Parse `dotnet test` / TRX results to report discovered, passed, failed and skipped counts and fail on zero tests |
| AR-1 to AR-4, AR-6 | Separate `Domain`/`Application`/`Infrastructure`/UI `.csproj` boundaries (`AR-3`); centralize input/path validation before writes/commands (`AR-4`, `AR-6`) |
| WK-6 | Separate worktrees with isolated `.dotnet-home`, test temp directories, local DB/port config and `--no-build`/unique output dirs |

## Gaps

| Rule | Why | Instead |
|---|---|---|
| XAML & PowerShell lint | `dotnet format` and Roslyn analyzers do not lint XAML bindings/layout or `.ps1` check scripts | Keep XAML thin (MVVM bindings to tested ViewModels); add PSScriptAnalyzer † and XML syntax checks |
| Live WPF UI, COM/drivers & installers | Headless CI cannot safely exercise live desktop windows, kernel/FS drivers, system tray or MSI/WiX installs | Keep business logic out of code-behind so `dotnet test` covers it; test UI/installers via FlaUI † or explicit disposable-VM checklists |
| VSTest hangs in restricted sandboxes | `dotnet test` data-collector sockets can stall or fail under locked-down sandboxes/user homes | Set checkout-local `DOTNET_CLI_HOME`, use `-m:1 -p:UseSharedCompilation=false` when needed, and bound test timeouts |

## Skeleton

`start` generates: `Directory.Build.props` (nullable, analyzers, warnings-as-errors),
`.editorconfig`, `<App>.csproj` (with `<DefaultItemExcludes>` excluding `tests\**` and scratch
folders) plus `<App>.Tests.csproj` (xUnit), `MainWindow.xaml` bound to a testable ViewModel,
`scripts/check.ps1`, `.github/workflows/ci.yml` (`windows-latest`) †, and self-contained `AGENTS.md`.

## Gotchas

- **User-level `.NET` sentinel failures:** Sandboxed or restricted agents often fail on `%USERPROFILE%\.dotnet`; set `DOTNET_CLI_HOME` to a git-ignored `.dotnet-home` folder inside the repo.
- **Test files compiled into the WinExe:** SDK-style `.csproj` globbing pulls in `tests/**`, `Installer/**` and `.dotnet-home/**` unless excluded with `<DefaultItemExcludes>` or `<Compile Remove>`.
- **WPF + WinForms namespace collisions:** Enabling `<UseWindowsForms>true</UseWindowsForms>` (e.g., for tray icons) with `<ImplicitUsings>enable</ImplicitUsings>` causes `System.Drawing` / `System.Windows.Forms` ambiguity unless explicitly removed via `<Using Remove>`.
- **Code-behind logic untestable headlessly:** Putting validation or I/O in `.xaml.cs` locks behavior behind the UI thread; keep logic in plain C# classes/ViewModels so `dotnet test` can verify it without a display.
