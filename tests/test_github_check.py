"""Simulate remote states without network traffic or changes to a checkout."""
import importlib.util
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch


SCRIPT = Path(__file__).resolve().parents[1] / "skills/indie-game-workflow/scripts/github_check.py"
spec = importlib.util.spec_from_file_location("github_check", SCRIPT)
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)


class Remote(unittest.TestCase):
    def test_read_only_status(self):
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder).resolve()
            skill = base / "skills" / "indie-game-workflow"
            skill.mkdir(parents=True)
            sha = "a" * 40
            tip = sha + "\trefs/heads/main"
            with patch.object(check, "SKILL", skill):
                with patch.object(check, "git", return_value=tip) as git:
                    standalone = check.check()
                    self.assertEqual(standalone["status"], "standalone")
                    self.assertIn(sha, standalone["guide"])
                    git.assert_called_once_with("ls-remote", "--exit-code",
                                                check.REPO + ".git", "refs/heads/main")
                (base / ".git").mkdir()
                for commit, status, expected in [(sha, "", "current"),
                                                 (sha, " M SKILL.md", "modified"),
                                                 ("b"*40, "", "different")]:
                    with patch.object(check, "git", side_effect=[tip, str(base), commit, status]) as git:
                        result = check.check()
                        self.assertEqual(result["status"], expected)
                        self.assertEqual(result["skill_modified"], bool(status))
                        self.assertEqual([c.args[0] for c in git.call_args_list],
                                         ["ls-remote", "rev-parse", "rev-parse", "status"])

    def test_unavailable_is_not_current(self):
        for error in (FileNotFoundError(), subprocess.TimeoutExpired("git", 12),
                      subprocess.CalledProcessError(1, "git")):
            with patch.object(check, "git", side_effect=error):
                self.assertEqual(check.check()["status"], "unavailable")
        with patch.object(check, "git", return_value="bad ref"):
            self.assertEqual(check.check()["status"], "unavailable")
