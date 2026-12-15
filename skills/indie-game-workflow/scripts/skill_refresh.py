"""Find relevant shared material without reading a project's history."""
import re
from pathlib import Path
import blender_library

ROOT = Path(__file__).resolve().parents[1]
REF = ROOT / "references"
AREAS = ("blender", "godot", "workflow")


def words(line):
    return set(re.findall(r"[^\W_]+", line.casefold()))


def refresh(since, area, query, limit):
    version, _ = blender_library.snapshot()
    folders = {name: REF / "sources" / "el4cteo" / name for name in AREAS[:2]}
    folders["workflow"] = REF
    files = {name: sorted(folder.glob("*.md")) for name, folder in folders.items()}
    report = {
        "version": version,
        "changed": None if since is None else since != version,
        "path": str(ROOT),
        "guides": {name: len(paths) for name, paths in files.items()},
        "entry": "references/engine-transfer.md",
        "scope": "Local reading only. Check the source and test in context. No projects read.",
    }
    if not query and not area:
        return report
    terms = words(query or "")
    matches = []
    for name, paths in files.items():
        if area and name != area:
            continue
        for path in paths:
            best = None
            section = ""
            code = False
            for n, line in enumerate(path.read_text(encoding="utf8").splitlines(), 1):
                if line.startswith("```"):
                    code = not code
                if code or not line.strip() or line.startswith("---"):
                    continue
                if line.startswith("#"):
                    section = line.lstrip("# ")
                if not section or "refresh --area" in line:
                    continue
                hit = words(line)
                if terms and not hit & terms:
                    continue
                score = 4 * len(terms & hit) + len(terms & words(section)) + len(terms & words(path.stem))
                if best is None or score > best[0]:
                    best = score, n, section, line.strip()
            if best is not None:
                score, n, section, line = best
                matches.append((-score, path.relative_to(ROOT).as_posix(), n, section, line))
    report["matches"] = [
        {"file": path, "line": n, "section": section[:120], "excerpt": line[:250]}
        for _, path, n, section, line in sorted(matches)[:limit]]
    return report
