"""Regression tests for 0.7.5 actionable model routing and pre-flight mismatch nudges."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

CONCRETE_MODEL_RE = re.compile(
    r"\b(?:opus|sonnet|haiku|gpt-\d[\w.-]*|o[134]-[\w.-]+|gemini-\d[\w.-]*|grok-\d[\w.-]*|llama[\s-]?\d[\w.-]*|qwen[\s-]?\d[\w.-]*|deepseek[\w.-]*)\b",
    re.IGNORECASE,
)


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def norm(text: str) -> str:
    """Collapse Markdown line wraps so prose assertions match across wrapped lines."""
    return re.sub(r"\s+", " ", text).lower()


def section(text: str, heading: str) -> str:
    match = re.search(rf"^## {re.escape(heading)}[^\n]*\n(.*?)(?=^## |\Z)", text, re.MULTILINE | re.DOTALL)
    if not match:
        raise AssertionError(f"Missing section heading: ## {heading}")
    return match.group(1)


class ModelRoutingTest(unittest.TestCase):
    def test_ac1_route_setup_writes_repo_record_and_agents_pointer(self) -> None:
        text = read("skills/route/SKILL.md")
        flat = norm(text)
        self.assertIn("${CLAUDE_PLUGIN_ROOT}/templates/model-routing.md", text)
        self.assertIn("../../templates/model-routing.md", text)
        self.assertIn("docs/model-routing.md", text)
        self.assertIn("AGENTS.md", text)
        self.assertRegex(flat, r"whether or not a feature was named|with or without a feature")
        self.assertRegex(flat, r"once (?:the developer agrees|agreed)")
        self.assertRegex(flat, r"(?:create|write|update)[^.]{0,60}docs/model-routing\.md")
        self.assertRegex(flat, r"root `agents\.md`")
        self.assertRegex(flat, r"pre-flight")
        self.assertRegex(
            flat,
            r"(?:zero|no)(?: concrete)? model names|never write concrete model names into `agents\.md`|model-name-free",
        )

    def test_ac2_recommend_only_execution_boundary(self) -> None:
        for path in ("skills/route/SKILL.md", "skills/spec/SKILL.md", "skills/review/SKILL.md"):
            flat = norm(read(path))
            self.assertRegex(
                flat,
                r"never launch[^.]{0,140}account[^.]{0,140}credential[^.]{0,140}probe[^.]{0,140}unapproved provider",
                f"{path} must explicitly forbid launching, changing accounts, asking credentials, probing APIs and unapproved providers",
            )

    def test_ac3_route_discovery_is_role_and_provider_first(self) -> None:
        sec1 = section(read("skills/route/SKILL.md"), "1.")
        ask_match = re.search(r"if unknown, ask first[^\n]*(?:\n  [^\n]*)*", sec1, re.IGNORECASE)
        self.assertIsNotNone(ask_match, "Section 1 must contain a discovery prompt for unknown setup")
        ask = norm(ask_match.group(0))
        role_pos = ask.find("role")
        provider_pos = ask.find("allowed providers")
        budget_pos = ask.find("budget")
        self.assertNotEqual(role_pos, -1, "Discovery prompt must ask for role assignments")
        self.assertNotEqual(provider_pos, -1, "Discovery prompt must ask for allowed providers")
        self.assertNotEqual(budget_pos, -1, "Discovery prompt must mention optional budget context")
        self.assertLess(role_pos, budget_pos, "Role discovery must precede optional budget context")
        self.assertLess(provider_pos, budget_pos, "Provider discovery must precede optional budget context")
        self.assertRegex(ask, r"(?:allowance|budget)[^.]{0,40}optional")

    def test_ac4_spec_preflight_mismatch_and_unknown_identity_stop(self) -> None:
        text = read("skills/spec/SKILL.md")
        lower = text.lower()
        preflight_pos = lower.find("## pre-flight")
        sec1_pos = lower.find("## 1.")
        self.assertNotEqual(preflight_pos, -1, "spec must define a pre-flight routing section")
        self.assertLess(preflight_pos, sec1_pos, "pre-flight check must appear before section 1")
        preflight = norm(section(text, "Pre-flight"))
        for pattern in (
            r"docs/model-routing\.md",
            r"outside that role|outside the[^\n]*role",
            r"cannot be verified|unknown",
            r"effort[^.]{0,50}directly observable",
            r"never guess",
            r"name your active model/host",
            r"continue here or move the work",
            r"wait for explicit human consent",
        ):
            self.assertRegex(preflight, pattern, f"spec pre-flight missing {pattern}")

    def test_ac5_review_preflight_mismatch_same_model_unrecorded_author_stop(self) -> None:
        text = read("skills/review/SKILL.md")
        lower = text.lower()
        preflight_pos = lower.find("## pre-flight")
        steps_pos = lower.find("## steps")
        self.assertNotEqual(preflight_pos, -1, "review must define a pre-flight routing section")
        self.assertLess(preflight_pos, steps_pos, "pre-flight check must appear before ## Steps")
        preflight = norm(section(text, "Pre-flight"))
        for pattern in (
            r"docs/model-routing\.md",
            r"outside the allowed reviewer role",
            r"same model",
            r"never recorded",
            r"no plan file yet",
            r"cannot be verified|unknown",
            r"effort[^.]{0,50}directly observable",
            r"continue or move the work",
            r"wait for explicit human consent",
        ):
            self.assertRegex(preflight, pattern, f"review pre-flight missing {pattern}")
        report = norm(section(text, "Report"))
        for token in ("reviewer model/host", "author model", "exemption"):
            self.assertIn(token, report, f"review Report section missing {token!r}")

    def test_ac6_scoped_exemption_and_plan_pr_model_tracking(self) -> None:
        for path in ("skills/spec/SKILL.md", "skills/review/SKILL.md", "templates/model-routing.md"):
            flat = norm(read(path))
            self.assertRegex(
                flat,
                r"exemption[^.]{0,60}(?:this piece of work only|this review|that piece of work only)",
                f"{path} must scope exemption to a single piece of work",
            )
            self.assertRegex(
                flat,
                r"(?:never edits or rewrites|does not rewrite|leaves)[^.]{0,30}`?docs/model-routing\.md`?",
                f"{path} must prohibit rewriting docs/model-routing.md on exemption",
            )
        plan = read("templates/plan.md")
        pr = read("templates/pull_request_template.md")
        self.assertIn("Models (spec / tests / code / review", plan)
        self.assertIn("Models (spec / tests / code / review", pr)
        routing_tpl = read("templates/model-routing.md")
        preflight_tpl = section(routing_tpl, "Pre-flight checks and exemptions")
        self.assertNotIn("<!--", preflight_tpl, "Pre-flight policy in templates/model-routing.md must be visible Markdown, not hidden in HTML comments")
        self.assertIn("pairing", routing_tpl.lower())
        self.assertIn("exemption", preflight_tpl.lower())
        plan_skill = norm(read("skills/plan/SKILL.md"))
        self.assertIn("author model", plan_skill)
        self.assertIn("exemption", plan_skill)

    def test_ac7_routine_work_quiet_and_red_zone_preserved(self) -> None:
        checks = [
            ("skills/route/SKILL.md", norm(read("skills/route/SKILL.md"))),
            ("skills/spec/SKILL.md", norm(section(read("skills/spec/SKILL.md"), "Pre-flight"))),
            ("framework/model-routing.md", norm(section(read("framework/model-routing.md"), "Pre-flight"))),
            ("templates/model-routing.md", norm(section(read("templates/model-routing.md"), "Pre-flight"))),
        ]
        for path, text in checks:
            self.assertRegex(text, r"routine work", f"{path} should keep routine work quiet")
            self.assertRegex(text, r"red-?zone", f"{path} should preserve red-zone stop rules")

    def test_ac8_single_model_preservation_and_template_agents_routing_free(self) -> None:
        tpl_agents = read("templates/AGENTS.md")
        self.assertNotIn("model-routing", tpl_agents.lower())
        self.assertNotIn("WK-7", tpl_agents)
        for skill in ("skills/spec/SKILL.md", "skills/review/SKILL.md"):
            flat = norm(section(read(skill), "Pre-flight"))
            self.assertIn("skip this check when no `docs/model-routing.md` exists", flat)
        for skill in ("skills/adopt/SKILL.md", "skills/start/SKILL.md"):
            flat = norm(read(skill))
            self.assertIn("docs/model-routing.md", flat)
            self.assertIn("pre-flight", flat)
            self.assertIn("model-name-free", flat)
            self.assertRegex(flat, r"(?:only )?if multi-model", f"{skill} must gate routing on multi-model opt-in")

    def test_ac9_wk7_alignment_validation_and_no_concrete_model_names(self) -> None:
        rules = read("framework/rules.md")
        wk7_match = re.search(r"^\| WK-7 \|[^\n]+$", rules, re.MULTILINE)
        self.assertIsNotNone(wk7_match)
        wk7 = wk7_match.group(0).lower()
        for token in ("different model", "pause", "unrecorded-author", "exemption", "agents.md"):
            self.assertIn(token, wk7, f"WK-7 row missing {token!r}")

        assess = norm(read("skills/assess/SKILL.md"))
        for token in ("docs/model-routing.md", "model-name-free root `agents.md` pre-flight pointer", "different-model", "scoped-exemption"):
            self.assertIn(token, assess, f"skills/assess/SKILL.md missing WK-7 grading update {token!r}")

        guide = norm(read("framework/model-routing.md"))
        self.assertIn("pre-flight", guide)
        self.assertIn("exemption", guide)

        validation = norm(read("framework/validation.md"))
        self.assertRegex(validation, r"reference-project session[^.]{0,120}`route`")
        self.assertIn("self-identification", validation)

        leaks: list[str] = []
        scan_paths = (
            list((ROOT / "framework").rglob("*.md"))
            + list((ROOT / "skills").rglob("*.md"))
            + list((ROOT / "templates").rglob("*.md"))
            + [ROOT / "README.md", ROOT / "AGENTS.md"]
        )
        for md in sorted(scan_paths):
            rel = md.relative_to(ROOT).as_posix()
            for num, line in enumerate(md.read_text(encoding="utf-8").splitlines(), 1):
                match = CONCRETE_MODEL_RE.search(line)
                if match:
                    leaks.append(f"{rel}:{num}: concrete model name {match.group(0)!r}")
        self.assertEqual(leaks, [], "\n".join(leaks))


if __name__ == "__main__":
    unittest.main()
