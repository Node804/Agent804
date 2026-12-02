"""Plugin manifests for Claude Code, Codex/Grok and Gemini CLI stay in sync."""

import json
import tempfile
import unittest
from pathlib import Path

from check import manifest_sync_errors


class ManifestSyncTest(unittest.TestCase):
    def setUp(self) -> None:
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)
        self.root = Path(self.dir.name)
        (self.root / ".claude-plugin").mkdir()
        base = {
            "name": "agent804",
            "version": "0.7.0",
            "description": "Harness kit",
            "author": {"name": "Node 804"},
            "license": "MIT",
        }
        (self.root / ".claude-plugin" / "plugin.json").write_text(json.dumps(base), encoding="utf-8")
        (self.root / "plugin.json").write_text(json.dumps(base), encoding="utf-8")
        gemini = {k: base[k] for k in ("name", "version", "description")}
        (self.root / "gemini-extension.json").write_text(json.dumps(gemini), encoding="utf-8")

    def test_matching_manifests_pass(self) -> None:
        self.assertEqual(manifest_sync_errors(self.root), [])

    def test_gemini_version_drift_fails(self) -> None:
        gemini_path = self.root / "gemini-extension.json"
        data = json.loads(gemini_path.read_text(encoding="utf-8"))
        data["version"] = "0.6.1"
        gemini_path.write_text(json.dumps(data), encoding="utf-8")
        errors = manifest_sync_errors(self.root)
        self.assertEqual(len(errors), 1)
        self.assertIn("gemini-extension.json", errors[0])

    def test_codex_version_drift_fails(self) -> None:
        codex_path = self.root / "plugin.json"
        data = json.loads(codex_path.read_text(encoding="utf-8"))
        data["version"] = "0.6.1"
        codex_path.write_text(json.dumps(data), encoding="utf-8")
        errors = manifest_sync_errors(self.root)
        self.assertEqual(len(errors), 1)
        self.assertIn("plugin.json", errors[0])


if __name__ == "__main__":
    unittest.main()
