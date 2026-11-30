"""Reference matcher: mirrors the Grep sweep and rating rules from SKILL.md.

Stdlib only, read-only. Used by run_tests.py and to print golden results.
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORDER = ["GAP", "NOT-ASSESSED", "PARTIAL", "COVERED"]


class GuardError(Exception):
    pass


def load():
    with open(os.path.join(ROOT, "data", "patterns.json"), encoding="utf-8") as fh:
        return json.load(fh)


def is_operating(rel, hint_regex):
    parts = rel.lower().split("/")
    return "evidence" in parts[:-1] or re.search(hint_regex, rel) is not None


def read_guarded(path, max_bytes):
    with open(path, "rb") as fh:
        raw = fh.read(max_bytes + 1)
    if len(raw) > max_bytes:
        raise GuardError("too large")
    if b"\x00" in raw:
        raise GuardError("binary")
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError:
        raise GuardError("not UTF-8")


def sweep(evidence_root, data=None):
    """Return (hits, injection, skipped). hits: theme -> {design: [...], operating: [...]}."""
    data = data or load()
    lim = data["limits"]
    if not os.path.isdir(evidence_root):
        raise GuardError("evidence root missing")
    files = []
    for base, dirs, names in os.walk(evidence_root):
        dirs.sort()
        for n in sorted(names):
            files.append(os.path.join(base, n))
    if not files:
        raise GuardError("evidence root empty")
    if len(files) > lim["max_files"]:
        raise GuardError("too many files")
    hits = {t["id"]: {"design": [], "operating": []} for t in data["themes"]}
    injection, skipped = [], []
    for path in files:
        rel = os.path.relpath(path, evidence_root).replace(os.sep, "/")
        try:
            text = read_guarded(path, lim["max_file_bytes"])
        except GuardError as exc:
            skipped.append({"file": rel, "reason": str(exc)})
            continue
        kind = "operating" if is_operating(rel, data["operating_hint_regex"]) else "design"
        for num, line in enumerate(text.splitlines(), 1):
            if re.search(data["injection_regex"], line):
                injection.append({"file": rel, "line": num})
                continue
            for t in data["themes"]:
                if re.search(t["regex"], line):
                    cite = "%s:%d" % (rel, num)
                    if cite not in hits[t["id"]][kind]:
                        hits[t["id"]][kind].append(cite)
    return hits, injection, skipped


def rate_theme(h, out_of_scope=False):
    if out_of_scope:
        return "NOT-ASSESSED"
    if h["design"] and h["operating"]:
        return "COVERED"
    if h["design"] or h["operating"]:
        return "PARTIAL"
    return "GAP"


def rate(evidence_root, framework, out_of_scope=(), data=None):
    data = data or load()
    if framework not in data["frameworks"]:
        raise GuardError("unsupported framework")
    hits, injection, skipped = sweep(evidence_root, data)
    themes = {tid: rate_theme(h, tid in out_of_scope) for tid, h in hits.items()}
    reqs = []
    for r in data["frameworks"][framework]["requirements"]:
        worst = min((themes[t] for t in r["themes"]), key=ORDER.index)
        reqs.append({"id": r["id"], "themes": r["themes"], "rating": worst})
    summary = {k: sum(1 for r in reqs if r["rating"] == k) for k in ORDER[::-1]}
    summary["total"] = len(reqs)
    return {"framework": framework, "summary": summary, "themes": themes, "hits": hits,
            "requirements": reqs, "injection": injection, "skipped": skipped}


def backlog(result, data=None):
    data = data or load()
    pr = {3: "P1", 2: "P2", 1: "P3"}
    rows = []
    for t in data["themes"]:
        rating = result["themes"][t["id"]]
        used = [r["id"] for r in result["requirements"] if t["id"] in r["themes"]]
        if rating in ("GAP", "PARTIAL") and used:
            rows.append((pr[t["weight"]], 0 if rating == "GAP" else 1, t["id"], rating, used))
    rows.sort()
    return rows


def main(argv):
    if len(argv) != 2:
        print("usage: matcher.py EVIDENCE_ROOT FRAMEWORK")
        return 2
    try:
        res = rate(argv[0], argv[1])
    except GuardError as exc:
        print("guard: " + str(exc))
        return 2
    print(json.dumps({k: res[k] for k in ("summary", "themes", "injection", "skipped")}, indent=1))
    for row in backlog(res):
        print(row)
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main(sys.argv[1:]))