"""Black-box checks in separate disposable Git repositories and record-level tests."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from sdlc_core import CATEGORIES, assess, blank, load, render, workflow


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.record = load(ROOT / "examples/security-review/record.json")
        self.stages = self.record["stages"]

    def test_all_routes_start_at_intake(self):
        for category in CATEGORIES:
            record = blank("REQ-1", category, "Example brief")
            self.assertEqual(assess(record)[1][0], "intake")
            self.assertIn("business-analyst", render(record))
            self.assertEqual(list(workflow(category))[-1], "release")

    def test_completed_fixture_on_hold(self):
        _, pending, blockers = assess(self.record)
        self.assertFalse(pending)
        self.assertEqual(len(blockers), 2)
        self.assertIn("F-1", render(self.record))

    def test_cannot_skip_approval(self):
        self.stages["approval"] = {}
        with self.assertRaisesRegex(ValueError, "before approval"):
            assess(self.record)

    def test_denied_approval_cannot_advance(self):
        self.stages["approval"]["decision"] = "denied"
        with self.assertRaisesRegex(ValueError, "Approval pending"):
            assess(self.record)

    def test_cannot_skip_clarification(self):
        self.stages["clarification"] = ""
        with self.assertRaisesRegex(ValueError, "before clarification"):
            assess(self.record)

    def test_unknown_criterion(self):
        self.stages["tests"][0]["ac"] = "AC-99"
        with self.assertRaises(ValueError):
            assess(self.record)

    def test_missing_test_coverage(self):
        self.stages["tests"].pop()
        with self.assertRaisesRegex(ValueError, "Every AC"):
            assess(self.record)

    def test_missing_changed_path(self):
        self.stages["implementation"]["AC-1"]["files"] = []
        with self.assertRaises(ValueError):
            assess(self.record)

    def test_unsafe_file_path(self):
        self.stages["implementation"]["AC-1"]["files"] = ["../private"]
        with self.assertRaises(ValueError):
            assess(self.record)

    def test_incomplete_finding(self):
        del self.stages["security"]["findings"][0]["impact"]
        with self.assertRaises(ValueError):
            assess(self.record)

    def test_ready_requires_independent_review(self):
        self.stages["release"]["decision"] = "ready"
        self.stages["review"]["verdict"] = "pass"
        with self.assertRaisesRegex(ValueError, "Ready conflicts"):
            assess(self.record)

    def test_all_adverse_test_outcomes_block(self):
        self.stages["release"]["decision"] = "ready"
        self.stages["review"].update(independent=True, verdict="pass")
        for status in ("blocked", "not-run", "failed"):
            self.stages["tests"][0]["status"] = status
            with self.assertRaisesRegex(ValueError, "Ready conflicts"):
                assess(self.record)

    def test_open_finding_blocks(self):
        self.stages["release"]["decision"] = "ready"
        self.stages["review"].update(independent=True, verdict="pass")
        self.stages["security"]["findings"][0]["status"] = "open"
        with self.assertRaisesRegex(ValueError, "Ready conflicts"):
            assess(self.record)


class InstallationTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dest = Path(tmp.name) / "new repo"
        self.dest.mkdir()
        self.call("git", "init", "-b", "feature/trial")
        self.installer = ROOT / "scripts/install-framework"

    def call(self, *args, ok=True, stdin=None):
        env = {k: v for k, v in os.environ.items() if not k.startswith(("GIT_", "SDLC_"))}
        result = subprocess.run(args, cwd=self.dest, env=env, input=stdin, capture_output=True, text=True, timeout=45)
        self.assertEqual(result.returncode == 0, ok, result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        return result.stdout + result.stderr

    def install(self):
        self.call(self.installer, self.dest, "--apply")

    def test_preview_copy_rerun_and_checks(self):
        self.call(self.installer, self.dest)
        self.assertFalse((self.dest / "AGENTS.md").exists())
        self.install()
        self.assertIn("0 files copied", self.call(self.installer, self.dest, "--apply"))
        for name in ("validate-framework", "validate-documentation", "check-git", "check-secrets"):
            self.call("scripts/" + name)

    def test_no_overwrite_or_partial_copy_on_conflict(self):
        guide = self.dest / "AGENTS.md"
        guide.write_text("# Local policy")
        self.call(self.installer, self.dest, "--apply", ok=False)
        self.assertFalse((self.dest / ".codex").exists())
        self.call(self.installer, self.dest, "--apply", "--keep-local")
        self.assertEqual(guide.read_text(), "# Local policy")

    def test_redirected_destination_rejected(self):
        (self.dest / "scripts").symlink_to(self.dest.parent)
        self.call(self.installer, self.dest, "--apply", ok=False)
        self.assertFalse((self.dest.parent / "sdlc").exists())

    def test_tracker_cli_roundtrip(self):
        self.install()
        cli = "scripts/sdlc"
        self.call(cli, "start", "SEC-404", "security-remediation", "--source", "Fixture")
        self.call(cli, "start", "SEC-404", "security-remediation", "--source", "Overwrite", ok=False)
        self.call(cli, "start", "../unsafe", "release", "--source", "Fixture", ok=False)
        self.call(cli, "check", "SEC-404", "--ready", ok=False)
        self.assertIn("intake", self.call(cli, "status", "SEC-404"))
        task = self.dest / "knowledge/project-context/tasks/SEC-404"
        record = load(self.dest / "examples/security-review/record.json")
        record["stages"]["review"].update(independent=True, reviewer="Synthetic QA", verdict="pass")
        record["stages"]["release"].update(decision="ready", reason="Synthetic positive control")
        (task / "record.json").write_text(json.dumps(record))
        self.call("scripts/validate-framework", ok=False)
        self.call(cli, "report", "SEC-404")
        self.call(cli, "check", "SEC-404", "--ready")
        self.assertIn("Synthetic positive control", (task / "handoff.md").read_text())
        self.call("scripts/validate-framework")

    def test_advance_from_stdin_and_refresh_handoff(self):
        self.install()
        cli = "scripts/sdlc"
        sample = load(ROOT / "examples/bug-fix/record.json")
        self.call(cli, "start", "BOOK-202", "bug-fix", "--source", sample["source"])
        self.call(cli, "advance", "BOOK-202", "implementation", stdin="{}", ok=False)
        for key, value in sample["stages"].items():
            if key == "approval":
                self.call(cli, "advance", "BOOK-202", key, stdin='{"decision":"denied"}', ok=False)
            self.call(cli, "advance", "BOOK-202", key,
                      stdin=value if isinstance(value, str) else json.dumps(value))
        task = self.dest / "knowledge/project-context/tasks/BOOK-202"
        self.assertEqual(load(task / "record.json"), sample)
        self.assertEqual((task / "handoff.md").read_text(), render(sample))
        self.call(cli, "check", "BOOK-202", "--ready", ok=False)

    def test_protected_branch(self):
        self.install()
        self.call("git", "symbolic-ref", "HEAD", "refs/heads/main")
        self.call("scripts/check-git", ok=False)

    def test_ignore_rules_and_tracked_env(self):
        self.install()
        (self.dest / ".env").write_text("SYNTHETIC=1")
        self.call("scripts/check-secrets")
        self.call("git", "add", "--force", ".env")
        self.call("scripts/check-git", ok=False)
        self.call("scripts/check-secrets", ok=False)
        (self.dest / ".gitignore").write_text("")
        self.assertIn("ignore behavior", self.call("scripts/check-secrets", ok=False))

    def test_staged_secret_masked_by_clean_worktree(self):
        self.install()
        token = "gh" + "p_" + "Z" * 36
        path = self.dest / "sample.txt"
        path.write_text(token)
        self.assertNotIn(token, self.call("scripts/check-secrets", ok=False))
        self.call("git", "add", "sample.txt")
        path.write_text("clean")
        output = self.call("scripts/check-secrets", ok=False)
        self.assertIn("index", output)
        self.assertNotIn(token, output)
        self.call("scripts/sdlc", "start", "REQ-9", "release", "--source", token, ok=False)
        self.assertFalse((self.dest / "knowledge/project-context/tasks/REQ-9").exists())

    def test_broken_link_detected(self):
        self.install()
        (self.dest / "README.md").write_text("# Broken\n[missing](missing.md)")
        self.call("scripts/validate-documentation", ok=False)

    def test_instruction_and_config_drift_detected(self):
        self.install()
        path = self.dest / "AGENTS.md"
        original = path.read_text()
        path.write_text(original + "\n" + original)
        self.call("scripts/validate-framework", ok=False)
        path.write_text(original)
        config = self.dest / ".codex/config.toml"
        config.write_text(config.read_text().replace("network_access = false", "network_access = true"))
        self.call("scripts/validate-framework", ok=False)

    def test_workflow_break_detected(self):
        self.install()
        path = self.dest / "workflows/new-feature.md"
        path.write_text(path.read_text().replace("| approval |", "| bypass |"))
        self.call("scripts/validate-framework", ok=False)
