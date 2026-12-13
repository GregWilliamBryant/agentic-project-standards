#!/usr/bin/env python3
"""Check that the HTML handbook carries every statement in docs/standards/agentic-project-standards.md,
and that the bundled copy is identical and skill references are stamped with the current standards version.

docs/standards/agentic-project-standards.md is the single source of truth. This script only reports drift;
it never rewrites a file. Exit status 1 if any copy is out of sync.
"""
import html, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SOURCE = "docs/standards/agentic-project-standards.md"
COPIES = ["docs/standards/agentic-project-standards.html"]


def norm(text):
    """Compare on alphanumerics only, so markup and spacing never matter."""
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = html.unescape(re.sub(r"<[^>]+>", "", text))
    return re.sub(r"[^a-z0-9]", "", text.lower())


def statements(md):
    """Yield (label, text) for each checkable statement in the markdown."""
    in_code = False
    para = []
    def flush():
        if para:
            yield_.append(" ".join(para)); para.clear()
    yield_ = []
    for line in md.splitlines():
        if line.startswith("```"):
            in_code = not in_code; flush(); continue
        if in_code or line.strip() == "---":
            continue
        if not line.strip():
            flush(); continue
        if line.startswith("|"):
            flush()
            cells = [c.strip() for c in line.strip().strip("|").split(" | ")]
            if not set("".join(cells)) <= set("- "):
                yield_.extend(cells)
            continue
        m = re.match(r"^\s*(?:[-*]|\d+\.)\s+(.*)", line)
        if m:
            flush(); para.append(m.group(1)); continue
        if line.rstrip().endswith(":") and not re.match(r"^\s*(?:[-*]|\d+\.)\s", line):
            flush(); continue  # list lead-ins are presentation, not statements
        if line.startswith("#"):
            flush(); yield_.append(line.lstrip("# ").strip()); continue
        if line.startswith("Status: "):
            flush(); continue
        if line.startswith(" ") and para:
            para.append(line.strip()); continue
        para.append(line.strip())
    flush()
    return yield_


def main():
    md = (ROOT / SOURCE).read_text()
    stmts = statements(md)
    version = re.search(r"^Status: (v[\d.]+)", md, re.M).group(1)
    failed = False
    for name in COPIES:
        page = norm((ROOT / name).read_text())
        # Ignore <style>/<script> noise by checking statements only.
        missing = [s for s in stmts if norm(s) and norm(s) not in page]
        ok_version = norm(version) in page
        print(f"{name}: version {version} {'ok' if ok_version else 'MISSING'}; "
              f"{len(stmts) - len(missing)}/{len(stmts)} statements present")
        for s in missing:
            print(f"  missing: {s[:140]}")
        failed |= bool(missing) or not ok_version
    # The standards copy bundled with standards-adopt must be identical.
    bundled = ROOT / ".claude/skills/standards-adopt/assets/agentic-project-standards.md"
    if not bundled.is_file() or bundled.read_text() != md:
        print(f"{bundled.relative_to(ROOT)}: differs from {SOURCE}; copy it over")
        failed = True
    else:
        print(f"{bundled.relative_to(ROOT)}: identical to {SOURCE}")
    # Skill references are derived from the standard; each carries a version stamp.
    for ref in sorted(ROOT.glob(".claude/skills/*/references/*.md")):
        m = re.match(r"<!-- standards-version: (v[\d.]+) -->", ref.read_text())
        stamp = m.group(1) if m else None
        rel = ref.relative_to(ROOT)
        if stamp != version:
            print(f"{rel}: stamp {stamp or 'MISSING'}, standards are {version}; review and restamp")
            failed = True
    sys.exit(1 if failed else 0)


main()
