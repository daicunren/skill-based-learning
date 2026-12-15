"""Behavior checks using disposable workspaces. No network, engine or real profile."""
import json
import os
from pathlib import Path
import re
import shutil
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
            [sys.executable, str(getattr(self, "helper", HELPER)), *map(str, args)],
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

    def test_different_workers_share_guidance_but_not_project_feedback(self):
        first = self.pin(self.one)
        other = self.cli("pin", self.two, "--keep-default")
        self.assertEqual(first["library"]["version"], other["library"]["version"])
        self.assertEqual(Path(self.cli("start")["root"]), self.one)
        self.save(first, "--topic", "animation")
        current = self.cli("start", "--here", self.one / "art")
        self.assertEqual(current["last"]["study_topic"], "animation")
        self.assertEqual(current["last"]["status"], "review")
        self.assertEqual(current["library"]["changes_since_project_pass"], [])
        self.assertNotIn("skill_files", current["last"])
        self.assertEqual(self.cli("start", "--here", self.two)["last"], {})
        self.cli("pin", self.two, "--keep-default", "--hub", self.hub, fail=True)

    def test_version_detects_new_guidance_and_missing_topic_in_standalone_copy(self):
        clone = self.base / "fresh skill"
        shutil.copytree(SKILL, clone)
        self.helper = clone / "scripts" / "lockin.py"
        first = self.pin(self.one)
        self.save(first)
        info = self.cli("start")
        self.assertIsNone(first["library"]["changes_since_project_pass"])
        with (clone / "references" / "blender.md").open("a", encoding="utf8") as f:
            f.write("\nA new verified review check.\n")
        (clone / "references/sources/scenario/hair/critique.md").unlink()
        self.save(info, fail=True)
        fresh = self.cli("start")
        self.assertEqual(fresh["library"]["changes_since_project_pass"],
                         ["blender/hair", "references/blender.md"])
        self.assertEqual(fresh["library"]["incomplete"], ["hair"])
        self.assertNotIn("hair", fresh["library"]["topics"])
        self.assertEqual(fresh["last"]["status"], "review")
        self.assertEqual(fresh["last"]["next"], "Try interruption")
        self.save(fresh)

    def test_chat_refresh_is_independent_of_project_and_other_readers(self):
        clone = self.base / "isolated"
        shutil.copytree(SKILL, clone)
        self.helper = clone / "scripts" / "lockin.py"
        first = self.cli("refresh")
        self.assertIsNone(first["changed"])
        self.assertFalse(self.store.exists())
        self.assertEqual(first["guides"]["blender"], 17)
        self.assertEqual(first["guides"]["godot"], 12)
        self.save(self.pin(self.one))
        with (clone / "scripts" / "godot_markers.gd").open("a") as f:
            f.write("\n# change\n")
        new = self.cli("refresh", "--since", first["version"],
                       "--area", "godot", "--query", "moving platforms")
        self.assertTrue(new["changed"])
        self.assertIn("/godot/physics.md", new["matches"][0]["file"])
        self.assertFalse(self.cli("refresh", "--since", new["version"])["changed"])
        self.assertTrue(self.cli("refresh", "--since", first["version"])["changed"])
        self.assertNotIn(str(self.one), json.dumps(new))
        self.assertNotIn("A was clearer", json.dumps(new))
        self.assertEqual(self.cli("start")["last"]["status"], "review")
        self.assertEqual(self.cli("start")["library"]["version"], new["version"])
        self.cli("refresh", "--area", "../outside", fail=True)

    def test_study_is_local_read_only_and_finds_real_passages(self):
        info = self.cli("start")
        self.assertEqual(len(info["library"]["topics"]), 11)
        self.assertFalse(info["library"]["incomplete"])
        found = self.cli("study", "bevel width", "--topic", "hard-surface", "--limit", "2")
        self.assertEqual(len(found["matches"]), 2)
        for hit in found["matches"]:
            self.assertEqual(hit["topic"], "hard-surface")
            source = (SKILL / hit["file"]).read_text(encoding="utf8").splitlines()
            self.assertIn(hit["excerpt"], " ".join(source[hit["line"]-1].split()))
        self.assertEqual(self.cli("study", "abcfqnohit")["matches"], [])
        self.cli("study", "--topic", "../outside", fail=True)
        self.cli("study", fail=True)
        self.assertFalse(self.store.exists())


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
