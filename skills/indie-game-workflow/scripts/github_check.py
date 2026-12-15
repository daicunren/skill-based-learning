"""Read the shared branch tip without pulling files or reading project records."""
import os
from pathlib import Path
import re
import subprocess

REPO = "https://github.com/daicunren/skill-based-learning"
SKILL = Path(__file__).resolve().parents[1]


def git(*args):
    return subprocess.run(
        ["git", "--no-optional-locks", *args], cwd=SKILL, timeout=12,
        env={**os.environ, "GIT_TERMINAL_PROMPT": "0", "GCM_INTERACTIVE": "never"},
        stdin=subprocess.DEVNULL, stderr=subprocess.DEVNULL, stdout=subprocess.PIPE,
        check=True, encoding="utf8", errors="replace",
    ).stdout.strip()


def check():
    report = {"repository": REPO, "branch": "main", "remote": None,
              "checkout": None, "skill_modified": None, "status": "unavailable"}
    try:
        tip = git("ls-remote", "--exit-code", REPO + ".git", "refs/heads/main")
        match = re.fullmatch(r"([0-9a-f]{40})\s+refs/heads/main", tip)
        if not match:
            return report
        remote = match[1]
        report.update(remote=remote, status="standalone",
                      guide=f"{REPO}/blob/{remote}/skills/indie-game-workflow/SKILL.md")
        if not (SKILL.parent.parent / ".git").exists():
            return report
        if Path(git("rev-parse", "--show-toplevel")).resolve() != SKILL.parent.parent:
            return report
        head = git("rev-parse", "--verify", "HEAD")
        dirty = bool(git("status", "--porcelain", "--untracked-files=all", "--", "."))
        state = "different" if head != remote else "modified" if dirty else "current"
        report.update(checkout=head, skill_modified=dirty, status=state)
    except (OSError, subprocess.SubprocessError):
        pass
    return report
