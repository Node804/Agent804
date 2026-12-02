"""Build and verify the single multi-host release archive for Claude, Codex/Grok and Gemini."""

import argparse
import hashlib
import json
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

from check import manifest_sync_errors

ROOT = Path(__file__).resolve().parent.parent
EXCLUDED_PREFIXES = (".git/", ".github/", "dist/")
EXCLUDED_PARTS = {"__pycache__", ".pytest_cache"}


def is_excluded(rel: str) -> bool:
    if rel.startswith(EXCLUDED_PREFIXES):
        return True
    parts = set(Path(rel).parts)
    if parts & EXCLUDED_PARTS:
        return True
    return rel.endswith((".local.md", ".pyc", ".zip"))


def collect_files(root: Path, tracked_only: bool) -> list[Path]:
    cmd = ["git", "ls-files"]
    if not tracked_only:
        cmd.extend(["--cached", "--others", "--exclude-standard"])
    result = subprocess.run(cmd, cwd=root, capture_output=True, text=True, check=True)
    files = []
    for line in result.stdout.splitlines():
        rel = line.strip().replace("\\", "/")
        if not rel or is_excluded(rel):
            continue
        path = root / rel
        if path.is_file():
            files.append(path)
    return sorted(files)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify_extracted(archive: Path) -> None:
    with tempfile.TemporaryDirectory(prefix="agent804 release verify ") as tmp:
        target = Path(tmp) / "extracted kit"
        with zipfile.ZipFile(archive) as zf:
            zf.extractall(target)
        for cmd in (
            [sys.executable, str(target / "scripts" / "check_skill_resources.py"), str(target)],
            [sys.executable, str(target / "scripts" / "check.py")],
        ):
            subprocess.run(cmd, cwd=target, check=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir", type=Path, default=ROOT / "dist")
    parser.add_argument("--expect-version", help="Fail unless all manifests match this version")
    parser.add_argument("--tracked-only", action="store_true",
                        help="Package only Git-tracked files (recommended for CI/release commits)")
    parser.add_argument("--verify", action="store_true",
                        help="Extract into a path with spaces and run resource + kit checks")
    args = parser.parse_args()

    errors = manifest_sync_errors(ROOT)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1

    version = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))["version"]
    if args.expect_version and version != args.expect_version:
        print(f"Manifest version {version!r} != expected {args.expect_version!r}", file=sys.stderr)
        return 1

    files = collect_files(ROOT, tracked_only=args.tracked_only)
    if not files:
        print("No files collected for release archive", file=sys.stderr)
        return 1

    out_dir = args.out_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    archive = out_dir / f"agent804-{version}.zip"
    with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for path in files:
            zf.write(path, path.relative_to(ROOT).as_posix())

    digest = sha256_file(archive)
    sums_file = out_dir / "SHA256SUMS.txt"
    sums_file.write_text(f"{digest}  {archive.name}\n", encoding="utf-8")

    if args.verify:
        verify_extracted(archive)

    print(f"Packaged {len(files)} files -> {archive} (sha256: {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
