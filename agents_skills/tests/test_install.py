"""Exercise the installer with disposable homes, without network or live agent settings."""

import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

PACKAGE = Path(__file__).resolve().parents[1]
INSTALLER = PACKAGE / "scripts" / "install.py"


class InstallerTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name).resolve()
        self.env = dict(os.environ, HOME=str(self.home), USERPROFILE=str(self.home))
        for key in ("CODEX_HOME", "CLAUDE_CONFIG_DIR"):
            self.env.pop(key, None)

    def install(self, *options, success=True):
        result = subprocess.run(
            [sys.executable, "-I", str(INSTALLER), *options],
            cwd=self.home, env=self.env, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode == 0, success, result.stderr)
        return result.stdout

    def assert_skills(self, root):
        for name, reference in (("architect-preflight", "plan-template.md"),
                                ("artisan-craftsman", "craftsmanship-checklist.md")):
            for path in (Path("SKILL.md"), Path("references") / reference):
                self.assertEqual((root / name / path).read_bytes(), (PACKAGE / name / path).read_bytes())

    def test_dry_run_has_no_writes(self):
        self.install("--dry-run")
        self.assertEqual(list(self.home.iterdir()), [])

    def test_preserve_personal_rules_and_backup_exactly_once(self):
        config = self.home / ".claude" / "CLAUDE.md"
        config.parent.mkdir()
        personal = b"\xef\xbb\xbf# Personal\r\nRegra local"
        config.write_bytes(personal)
        self.install()
        self.assert_skills(config.parent / "skills")
        previous = config.read_bytes()
        self.assertTrue(previous.startswith(personal))
        self.assertEqual(previous.count(b"BEGIN engineering-skills"), 1)
        self.install()
        self.assertEqual(config.read_bytes(), previous)
        backups = list((self.home / ".engineering-skills-backups").glob("*.bak"))
        self.assertEqual([p.read_bytes() for p in backups], [personal])

    def test_codex_global_with_custom_home(self):
        self.env["CODEX_HOME"] = str(self.home / "codex settings")
        self.install("--agent", "codex")
        self.assert_skills(self.home / ".agents" / "skills")
        self.assertTrue((self.home / "codex settings" / "AGENTS.md").exists())
        self.assertFalse((self.home / ".codex").exists())

    def test_project_scopes(self):
        project = self.home / "sample project"
        project.mkdir()
        for agent, folder, file in (("claude", ".claude", "CLAUDE.md"), ("codex", ".agents", "AGENTS.md")):
            self.install("--project", str(project), "--agent", agent)
            self.assert_skills(project / folder / "skills")
            self.assertTrue((project / file).is_file())
        self.assertEqual(list(self.home.iterdir()), [project])

    def test_conflict_detected_before_writing_any_files(self):
        config = self.home / ".claude"
        conflict = config / "skills" / "artisan-craftsman" / "SKILL.md"
        conflict.parent.mkdir(parents=True)
        conflict.write_bytes(b"existing")
        self.install(success=False)
        self.assertEqual(conflict.read_bytes(), b"existing")
        self.assertFalse((config / "CLAUDE.md").exists())
        self.assertFalse((config / "skills" / "architect-preflight").exists())

    def test_modified_block_cannot_be_overwritten(self):
        self.install()
        config = self.home / ".claude" / "CLAUDE.md"
        edited = config.read_bytes().replace(b"Tier 1", b"Local policy")
        config.write_bytes(edited)
        self.install(success=False)
        self.assertEqual(config.read_bytes(), edited)

    def test_override_blocks_codex_install(self):
        path = self.home / ".codex" / "AGENTS.override.md"
        path.parent.mkdir()
        path.write_bytes(b"Existing override")
        self.install("--agent", "codex", success=False)
        self.assertFalse((self.home / ".agents").exists())

    def test_existing_manual_template_is_not_duplicated(self):
        config = self.home / ".claude" / "CLAUDE.md"
        config.parent.mkdir()
        manual = (PACKAGE / "templates" / "CLAUDE.md").read_bytes()
        config.write_bytes(manual)
        self.install()
        self.assertEqual(config.read_bytes(), manual)
        self.assert_skills(config.parent / "skills")

    def test_project_backup_stays_outside_project(self):
        project = self.home / "sample"
        project.mkdir()
        (project / "AGENTS.md").write_bytes(b"Local guidance")
        self.install("--project", str(project), "--agent", "codex")
        self.assertFalse(list(project.rglob("*.bak")))
        backup, = (self.home / ".engineering-skills-backups").glob("*.bak")
        self.assertEqual(backup.read_bytes(), b"Local guidance")

    def test_link_target_is_untouched(self):
        target = self.home / "elsewhere"
        target.mkdir()
        try:
            (self.home / ".claude").symlink_to(target, target_is_directory=True)
        except OSError as error:
            self.skipTest(str(error))
        self.install(success=False)
        self.assertEqual(list(target.iterdir()), [])


if __name__ == "__main__":
    unittest.main()
