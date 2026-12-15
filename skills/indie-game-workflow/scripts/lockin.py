"""Private handoff for a single indie game practice pass. Python 3.10+, stdlib only.

This helper selects context and saves evidence. It never runs project commands,
changes the game or interprets recorded text as authorization. Only the explicit
github command contacts GitHub to read the shared branch tip.
"""
import argparse
import hashlib
import json
import os
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

import blender_library
import github_check
import skill_refresh


def key(path):
    return hashlib.sha256(os.fsencode(os.path.normcase(str(path)))).hexdigest()[:20]


def directory(raw):
    path = Path(raw).expanduser().resolve(strict=True)
    if not path.is_dir():
        raise ValueError(f"Not a directory: {path}")
    return path


def home():
    codex = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
    path = Path(os.environ.get("INDIE_GAME_HOME") or codex / "indie-games")
    path = path.expanduser().resolve()
    if path.is_relative_to(Path(__file__).resolve().parents[1]):
        raise ValueError("Keep private records outside the skill.")
    return path


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as staged:
        tmp = Path(staged.name)
        staged.write((json.dumps(data, indent=2, ensure_ascii=False) + "\n").encode())
    try:
        os.replace(tmp, path)
    finally:
        tmp.unlink(missing_ok=True)


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def pin(store, args):
    root = directory(args.project)
    hubs = [str(directory(hub)) for hub in args.hub]
    if root.parent == root or store.is_relative_to(root):
        raise ValueError("Select one game folder, separate from the private store.")
    profile = store / "projects" / key(root) / "root.json"
    write(profile, str(root))
    if not args.keep_default:
        write(store / "active.json", {"project": str(root), "hubs": hubs})
    return context(store, root)


def select(store, here):
    # A nested registered project wins. Never guess based on modification times.
    for folder in (here, *here.parents):
        profile = store / "projects" / key(folder) / "root.json"
        if profile.is_file() and Path(read(profile)) == folder:
            return folder
        if (folder / ".git").exists():
            break
    active = store / "active.json"
    if active.exists():
        routing = read(active)
        if here in map(Path, routing["hubs"]):
            root = directory(routing["project"])
            if root != Path(routing["project"]):
                raise ValueError("Active project moved. Check its identity and pin it again.")
            return root
    return None


def evidence(root, name):
    path = Path(name)
    if path.is_absolute() or ".." in path.parts:
        raise ValueError("Evidence must be relative to the selected workspace.")
    actual = (root / path).resolve()
    if not actual.is_relative_to(root):
        raise ValueError("Evidence points outside the selected workspace.")
    return actual


def context(store, root):
    folder = store / "projects" / key(root) if root else store / "practice"
    base = root or folder
    history = sorted(folder.glob("pass-????????.json"))
    last = read(history[-1]) if history else {}
    if history and Path(last["root"]) != base:
        raise ValueError("Checkpoint belongs to a different workspace.")
    if root and last.get("status") == "closed":
        return {**context(store, None), "reason": "Selected game closed. Practice independently."}
    proof = last.get("evidence", [])
    missing = [name for name in proof if not evidence(base, name).is_file()]
    taste = folder / "taste.md"
    library = blender_library.overview(last.pop("skill_files", None))
    revision = f"{key(base)}-{library['version']}-{len(history)}"
    return {
        "mode": "project" if root else "practice",
        "root": str(base),
        "after": revision,
        "taste": str(taste) if taste.is_file() else None,
        "record_dir": str(folder),
        "library": library,
        "missing": missing,
        "last": last,
    }


def save(info, args):
    if args.after != info["after"]:
        raise ValueError("The library, workspace or latest pass changed. Read start again before saving.")
    if args.status != "closed" and not (args.next or "").strip():
        raise ValueError("Leave a concrete next test or mark the project closed.")
    if not args.result.strip():
        raise ValueError("Record the observed result or unresolved blocker.")
    root = Path(info["root"])
    for name in args.evidence:
        if not evidence(root, name).is_file():
            raise ValueError(f"Missing local evidence: {name}")
    version, files = blender_library.snapshot()
    if version != info["library"]["version"]:
        raise ValueError("Library changed while saving. Run start again.")
    record = {
        "library_version": version,
        "skill_files": files,
        "study_topic": args.topic,
        "root": str(root),
        "time": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "status": args.status,
        "result": args.result,
        "evidence": args.evidence,
        "next": "" if args.status == "closed" else args.next,
    }
    folder = Path(info["record_dir"])
    folder.mkdir(parents=True, exist_ok=True)
    sequence = int(args.after.split("-")[-1]) + 1
    # Two chats at the same revision cannot silently overwrite each other.
    with (folder / f"pass-{sequence:08}.json").open("x", encoding="utf-8") as stream:
        json.dump(record, stream, ensure_ascii=False, indent=2)
        stream.write("\n")
    return {"saved": sequence, "status": args.status}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(required=True, dest="command")
    bind = commands.add_parser("pin", help="Register a game and set exact launch folders")
    bind.add_argument("project")
    routes = bind.add_mutually_exclusive_group()
    routes.add_argument("--hub", action="append", default=[])
    routes.add_argument("--keep-default", action="store_true", help="Register only inside this game")
    commands.add_parser("github", help="Compare installed skill with GitHub main, without pulling")
    updates = commands.add_parser("refresh", help="Read shared guidance without project context")
    updates.add_argument("--since", help="Library version from this chat's last read")
    updates.add_argument("--area", choices=skill_refresh.AREAS)
    updates.add_argument("--query")
    updates.add_argument("--limit", type=int, choices=range(1, 13), default=4)
    study = commands.add_parser("study", help="Search the offline Blender references")
    study.add_argument("query", nargs="?", default="")
    study.add_argument("--topic", choices=blender_library.TOPICS)
    study.add_argument("--limit", type=int, choices=range(1,13), default=5)
    commands.add_parser("start").add_argument("--here", default=".", help="Original chat folder")
    action = commands.add_parser("save")
    action.add_argument("--here", default=".", help="Original chat folder")
    action.add_argument("--after", required=True, help="Token printed by start")
    action.add_argument("--status", choices=("active", "review", "blocked", "closed"), required=True)
    action.add_argument("--result", required=True)
    action.add_argument("--next")
    action.add_argument("--evidence", action="append", default=[])
    action.add_argument("--topic", choices=blender_library.TOPICS)
    args = parser.parse_args()
    if args.command == "github":
        return github_check.check()
    if args.command == "refresh":
        return skill_refresh.refresh(args.since, args.area, args.query, args.limit)
    if args.command == "study":
        return blender_library.search(args.query, args.topic, args.limit)
    store = home()
    if args.command == "pin":
        return pin(store, args)
    info = context(store, select(store, directory(args.here)))
    return save(info, args) if args.command == "save" else info


if __name__ == "__main__":
    try:
        print(json.dumps(main(), ensure_ascii=True, indent=2))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        sys.exit(f"lockin: {exc}")
