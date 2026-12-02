# Host: Gemini CLI and Antigravity (Draft integration)

Documentation-informed guidance; live host exercise pending. Record the actual client,
version, model, OS/shell and capability results in the [host record](../../templates/agent-host.md).
Do not infer live enforcement or model parity from documentation or file presence alone.

## Instructions and skills

Use root `AGENTS.md` as the shared policy (`IN-1`), with concise scoped additions where
directories differ (`IN-4`). Gemini CLI natively reads `AGENTS.md` alongside `GEMINI.md`;
keep `GEMINI.md` as a brief pointer (`@AGENTS.md`) rather than duplicating rules. Inspect
discovered instruction files, precedence and overrides in the active session.

For skills (`IN-7`), Gemini CLI and Antigravity support progressive-disclosure `SKILL.md`
directories under `.gemini/skills/`, `.agents/skills/`, user directories or extensions
(discovering `name` and `description` first and loading instructions on demand). The kit
ships a root `gemini-extension.json` (kept in sync with the Claude and Codex/Grok manifests)
so `gemini extensions install <path-or-repo>` can install the intact folder cleanly without
breaking relative paths (live extension install trial pending).

- **Self-contained project workflows (recommended):** keep daily developer workflows inside
  `AGENTS.md` or standalone copies in `.agents/skills/` / `.gemini/skills/` that reference
  only repository-local files. Any developer cloning the repo then needs no external kit.
- **Using the intact Agent804 kit (maintainer setup/audit):** keep `skills/`, `framework/`
  and `templates/` together. Copying a lone `skills/<name>` folder without linking breaks
  `../../framework/` and `../../templates/` references. On Windows, prefer pointing at the
  intact kit directly or using directory links where supported rather than partial copies.

## Setup and verification

1. Merge host-specific permission/sandbox settings only when supported and authorized by the
   operator; keep stricter managed/user rules intact and never store production secrets in
   config or workspace files (`GR-1`).
2. Run the project's declared check command directly against current changes and report actual
   commands, scope and results (`GR-4`, `CK-1`). Independent CI remains the merge gate (`CK-8`).
3. Exercise instruction/skill discovery and safe action boundaries using the
   [capability checklist](README.md). Tool/sandbox approval is not human consent for design,
   criteria or merge (`GR-7`).
4. Do not install custom Stop loops automatically (`GR-8` is opt-in Trial only; no Stop
   adapter ships in this kit).

## Model behavior notes

- **Large-context synthesis:** newer Gemini models handle cross-file assessment and review
  cleanly, reducing truncation misses, though retrieval still requires source verification
  (`IN-8`).
- **Same guardrails still apply:** higher capability does not eliminate completion bias or
  scope creep. Independent acceptance tests (`TS-3`), no test weakening (`TS-4`), small scoped
  diffs (`WK-1`) and fresh-context review (`RV-2`) remain required.
- **Instruction pruning (`MS-3`):** re-check project rules as models advance and remove
  defensive micro-rules a newer model no longer needs.
