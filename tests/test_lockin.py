"""Behavior checks using disposable workspaces. No network, engine or real profile."""
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "indie-game-workflow"
HELPER = SKILL / "scripts" / "lockin.py"


class Handoff(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.base = Path(work.name).resolve()
        self.store = self.base / "records"
        self.hub = self.base / "games"
        self.one = self.hub / "Game A"
        self.two = self.hub / "乙"
        for game in (self.one, self.two):
            (game / "art").mkdir(parents=True)
            (game / ".git").mkdir()

    def cli(self, *args, fail=False):
        p = subprocess.run(
            [sys.executable, str(HELPER), *map(str, args)],
            cwd=self.hub, capture_output=True, text=True, encoding="utf-8",
            env={**os.environ, "INDIE_GAME_HOME": str(self.store), "PYTHONUTF8": "1"},
        )
        if fail:
            self.assertNotEqual(p.returncode, 0, p.stdout)
            self.assertNotIn("Traceback", p.stderr)
            return
        self.assertEqual(p.returncode, 0, p.stderr)
        return json.loads(p.stdout)

    def pin(self, game):
        return self.cli("pin", game, "--hub", self.hub)

    def save(self, result, *args, fail=False, status="review"):
        return self.cli("save", "--after", result["after"], "--result", "A was clearer",
                        "--next", "Try interruption", "--status", status, *args, fail=fail)

    def test_first_start_does_not_write_to_unknown_game(self):
        info = self.cli("start")
        self.assertEqual(info["mode"], "practice")
        self.assertFalse(self.store.exists())
        self.save(info)
        self.assertEqual(self.cli("start")["last"]["next"], "Try interruption")
        self.assertFalse(list(self.hub.rglob("*.json")))

    def test_nested_game_takes_precedence_and_unregistered_sibling_is_isolated(self):
        self.pin(self.one)
        self.assertEqual(self.cli("start", "--here", self.two)["mode"], "practice")
        self.pin(self.two)
        self.assertEqual(Path(self.cli("start")["root"]), self.two)
        self.assertEqual(Path(self.cli("start", "--here", self.one / "art")["root"]), self.one)
        (self.one / "art" / ".git").mkdir()
        self.assertEqual(self.cli("start", "--here", self.one / "art")["mode"], "practice")

    def test_round_trip_and_missing_proof(self):
        info = self.pin(self.one)
        proof = self.one / "art" / "pair.md"
        proof.write_text("test")
        taste = Path(info["record_dir"]) / "taste.md"
        taste.write_text("The creator has not chosen")
        self.save(info, "--evidence", "art/pair.md")
        current = self.cli("start")
        self.assertEqual(current["last"]["status"], "review")
        self.assertEqual(Path(current["taste"]), taste)
        self.assertEqual(current["missing"], [])
        proof.unlink()
        self.assertEqual(self.cli("start")["missing"], ["art/pair.md"])
        self.assertEqual(taste.read_text(), "The creator has not chosen")

    def test_stale_writer_and_switched_project(self):
        first = self.pin(self.one)
        self.save(first)
        self.save(first, fail=True)
        fresh = self.cli("start")
        self.pin(self.two)
        self.save(fresh, fail=True)
        self.assertEqual(self.cli("start")["last"], {})
        self.assertEqual(self.cli("start", "--here", self.one)["last"], fresh["last"])

    def test_missing_and_outside_evidence_do_not_commit(self):
        info = self.pin(self.one)
        (self.hub / "secret.txt").write_text("private")
        for bad in ["absent", "../secret.txt", str(self.hub / "secret.txt")]:
            self.save(info, "--evidence", bad, fail=True)
        self.assertEqual(self.cli("start")["after"], info["after"])

    def test_closed_game_stays_closed(self):
        self.save(self.pin(self.one), status="closed")
        clean = self.cli("start")
        self.assertEqual(clean["mode"], "practice")
        self.assertFalse(clean["last"])
        self.save(clean)
        self.assertEqual(self.cli("start", "--here", self.one)["mode"], "practice")
        self.assertEqual(len(list((self.store / "projects").rglob("pass-*.json"))), 1)

    def test_moved_project_cannot_redirect_a_handoff(self):
        info = self.pin(self.one)
        self.one.rename(self.hub / "different")
        self.cli("start", fail=True)
        self.save(info, fail=True)


class Package(unittest.TestCase):
    def test_local_links_resolve_without_the_original_checkout(self):
        docs = [ROOT / "README.md", ROOT / "AGENTS.md", SKILL / "SKILL.md"]
        docs.extend((SKILL / "references").glob("*.md"))
        for doc in docs:
            for target in re.findall(r"\]\(([^)\s]+)\)", doc.read_text(encoding="utf-8")):
                if "://" in target:
                    continue
                file = (doc.parent / target.split("#")[0]).resolve()
                with self.subTest(doc=doc.name, link=target):
                    self.assertTrue(file.is_relative_to(ROOT) and file.exists())


if __name__ == "__main__":
    unittest.main()
