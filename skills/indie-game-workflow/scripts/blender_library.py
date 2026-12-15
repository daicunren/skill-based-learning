"""Read-only local reference search and skill versioning. Python 3.10+, stdlib."""
import hashlib
import re
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
SOURCES = SKILL / "references" / "sources" / "scenario"
TOPICS = ("sculpting", "retopology", "hair", "rigging", "animation", "hard-surface",
          "uv-baking", "texturing-shading", "geometry-nodes", "lighting-rendering",
          "previs-storyboard")
DOCS = ("critique.md", "expert-notes.md", "sources.md")


def snapshot():
    """Include local uncommitted improvements and files read through a linked skill."""
    paths = [SKILL / "SKILL.md", *(SKILL / "references").rglob("*.md"),
             *(SKILL / "scripts").glob("*.py"), *(SKILL / "scripts").glob("*.gd"), *(SKILL / "agents").glob("*.yaml")]
    groups = {}
    for path in sorted(paths):
        if not path.is_file():
            continue
        rel = path.relative_to(SKILL).as_posix()
        group = rel
        if path.is_relative_to(SOURCES) and path.parent != SOURCES:
            group = "blender/" + path.parent.name
        digest = groups.setdefault(group, hashlib.sha256())
        digest.update(rel.encode() + b"\0")
        digest.update(hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).digest())
    entries = {k: v.hexdigest()[:16] for k, v in groups.items()}
    version = hashlib.sha256(repr(sorted(entries.items())).encode()).hexdigest()[:16]
    return version, entries


def overview(previous):
    version, entries = snapshot()
    missing = [topic for topic in TOPICS
               if any(not (SOURCES / topic / doc).is_file() for doc in DOCS)]
    return {
        "version": version,
        "path": str(SKILL),
        "changes_since_project_pass": None if previous is None else sorted(
            k for k in entries.keys() | previous.keys() if entries.get(k) != previous.get(k)),
        "guide": "references/blender-training.md",
        "topics": [t for t in TOPICS if t not in missing],
        "incomplete": missing,
    }


def search(query, topic=None, limit=5):
    """Find evidence by selected topic and/or plain words. No network or execution."""
    words = set(re.findall(r"\w+", (query or "").casefold().replace("_", " ")))
    if not words and not topic:
        raise ValueError("Choose a topic or search terms.")
    if topic is not None and topic not in TOPICS:
        raise ValueError("Unknown Blender topic")
    matches = []
    for name in ([topic] if topic else TOPICS):
        for doc in DOCS:
            path = SOURCES / name / doc
            if not path.is_file():
                continue
            heading = ""
            for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                if line.startswith("#"):
                    heading = line.lstrip("# ")
                if not words and (doc != DOCS[0] or not line.startswith("## ")):
                    continue
                clean = " ".join(line.split())
                if not clean or clean[0:3] == "---":
                    continue
                tokens = set(re.findall(r"\w+", clean.casefold().replace("_", " ")))
                score = len(words & tokens)
                if words and not score:
                    continue
                matches.append((-score, DOCS.index(doc), name, number, {
                    "topic": name, "file": path.relative_to(SKILL).as_posix(),
                    "line": number, "section": heading[:130], "excerpt": clean[:300]}))
    return {"scope": "Local references only. Confirm context and test before adoption.",
            "matches": [row[-1] for row in sorted(matches)[:limit]]}
