#!/usr/bin/env python3
"""Inventory and conformance audit for the agentic project standards.

  audit.py [repo] --inventory   list instruction-bearing files to classify
  audit.py [repo] --problems    problem spots: dangling links, duplicated text,
                                oversized, orphaned, stale-named and double-entry docs
  audit.py [repo] --tasks       files holding tasks, plans or roadmaps (incl. .local/)
  audit.py [repo] --check       run mechanical conformance checks (S1-S16)

Read-only. Exit status of --check is 1 if any check FAILs.
"""
import argparse, fnmatch, os, re, subprocess, sys
from pathlib import Path

SKIP_DIRS = {".git", "node_modules", "dist", "build", ".venv", "venv", "__pycache__",
             ".idea", ".next", "target", "vendor", ".local", "tests", "test", "fixtures"}
DOC_EXTS = {".md", ".txt", ".yaml", ".yml", ".org", ".rst"}

INSTRUCTION_GLOBS = [
    "AGENTS.md", "CLAUDE.md", "GEMINI.md", ".cursorrules", ".windsurfrules",
    ".cursor/rules/*", ".github/copilot-instructions.md",
    ".claude/rules/*", ".claude/agents/*", ".claude/commands/*", ".claude/skills/*/SKILL.md",
    ".opencode/*", ".opencode/*/*", ".agent/*", ".agent/*/*", ".agents/*",
    "README*", "CONTRIBUTING*", "docs/*.md", "docs/*/*.md", "docs/*/*/*.md",
]
COMPETING_GLOBS = ["ROADMAP*", "roadmap*", "PLAN*", "plan*", "*.plan.md", "TODO*", "todo*",
                   "TASKS*", "docs/plans/*", "docs/roadmap/*", "docs/milestones/*",
                   "docs/specs/*", "specs/*", "plans/*", "tasks/*"]
REQUIRED_DESIGN = ["Context", "Goals", "Non-goals", "Guiding principles",
                   "Success statement", "Roadmap"]
STATES = {"Todo", "In progress", "Complete"}
SPEC_SECTIONS = ["Intent", "Requirements", "Tasks", "Outcomes"]


def tracked_files(root, include_local=False):
    """Every non-skipped file, relative posix path."""
    skip = SKIP_DIRS - {".local"} if include_local else SKIP_DIRS
    out = []
    for dp, dn, fn in os.walk(root):
        dn[:] = [d for d in dn if d not in skip]
        for f in fn:
            out.append(Path(dp, f).relative_to(root).as_posix())
    return sorted(out)


def is_doc(path):
    return Path(path).suffix.lower() in DOC_EXTS or "." not in Path(path).name


def matches(path, globs):
    return any(fnmatch.fnmatch(path, g) or fnmatch.fnmatch(Path(path).name, g)
               if "/" not in g else fnmatch.fnmatch(path, g) for g in globs)


def read(p):
    try:
        return Path(p).read_text(errors="replace")
    except OSError:
        return ""


def local_ignored(root):
    try:
        r = subprocess.run(["git", "-C", str(root), "check-ignore", "-q", ".local/x"],
                           capture_output=True)
        if r.returncode in (0, 1) and (root / ".git").exists():
            return r.returncode == 0
    except FileNotFoundError:
        pass
    gi = read(root / ".gitignore")
    return any(re.fullmatch(r"/?\.local/?\*?", l.strip()) for l in gi.splitlines())


def inventory(root):
    files = tracked_files(root)
    print("# Instruction-bearing files (classify each; see references/classification.md)")
    seen = set()
    for f in files:
        if matches(f, INSTRUCTION_GLOBS) and f not in seen:
            seen.add(f)
            n = len(read(root / f).splitlines())
            print(f"{f}\t{n} lines")
    print("\n# Possible competing structures (roadmaps, plans, todos, task lists)")
    for f in files:
        if matches(f, COMPETING_GLOBS) and f not in seen and is_doc(f):
            print(f"{f}\t{len(read(root / f).splitlines())} lines")
    print("\n# Other local/agent state directories")
    for d in sorted(p.name for p in root.iterdir() if p.is_dir()):
        if d in {".local", ".agent", ".agents", ".opencode", ".claude", ".cursor"}:
            print(d + "/")
    if (root / ".local").is_dir():
        for p in sorted((root / ".local").iterdir()):
            print(f".local/{p.name}" + ("/" if p.is_dir() else ""))
    print(f"\n# Greenfield? {'yes' if len(seen) == 0 and not (root / 'docs').exists() else 'no'}")



LINK_RE = re.compile(r"(?<!\!)\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
STALE_RE = re.compile(r"(^|[-_.])(old|deprecated|legacy|backup|bak|wip|draft|obsolete|copy|v\d+)([-_.]|$)", re.I)


def strip_code(text):
    return re.sub(r"```.*?```", "", text, flags=re.S)


def problems(root):
    files = [f for f in tracked_files(root) if f.endswith(".md")]
    texts = {f: read(root / f) for f in files}

    print("# Dangling links (relative links whose target does not exist)")
    n = 0
    targets = set()
    for f, t in texts.items():
        for i, line in enumerate(strip_code(t).splitlines(), 1):
            for m in LINK_RE.finditer(line):
                href = m.group(1).split("#")[0]
                if not href or re.match(r"^[a-z]+:", href) or href.startswith("mailto:"):
                    continue
                base = root if href.startswith("/") else (root / f).parent
                tgt = (base / href.lstrip("/")).resolve()
                try:
                    targets.add(tgt.relative_to(root).as_posix())
                except ValueError:
                    pass
                if not tgt.exists():
                    n += 1
                    print(f"{f}: -> {m.group(1)}")
    print(f"({n} found)\n")

    print("# Duplicated text (same paragraph in more than one file)")
    seen = {}
    for f, t in texts.items():
        for para in re.split(r"\n\s*\n", strip_code(t)):
            norm = re.sub(r"\s+", " ", para).strip().lower()
            if len(norm) >= 160 and not norm.startswith(("|", "#")):
                seen.setdefault(norm, set()).add(f)
    dupes = [(sorted(v), k) for k, v in seen.items() if len(v) > 1]
    for fs, k in dupes[:30]:
        print(f"{' = '.join(fs)}\n    \"{k[:100]}...\"")
    print(f"({len(dupes)} duplicated paragraphs)\n")

    print("# Oversized instruction or doc files (over 400 lines; consider splitting)")
    for f, t in texts.items():
        if len(t.splitlines()) > 400:
            print(f"{f}\t{len(t.splitlines())} lines")
    print()

    print("# Orphaned docs (under docs/ or .agent*/ and never linked from another markdown file)")
    for f in files:
        if (f.startswith(("docs/", ".agent")) and f not in targets
                and Path(f).name.lower() not in {"readme.md", "index.md"}):
            print(f)
    print()

    print("# Stale-looking names")
    for f in tracked_files(root):
        if matches(f, INSTRUCTION_GLOBS + COMPETING_GLOBS) and STALE_RE.search(Path(f).stem):
            print(f)
    print()

    print("# Double entry points (instruction content split across tool files)")
    cm, am = root / "CLAUDE.md", root / "AGENTS.md"
    if cm.is_file() and am.is_file() and not is_pointer(read(cm)):
        print(f"CLAUDE.md ({len(read(cm).splitlines())} lines) and AGENTS.md "
              f"({len(read(am).splitlines())} lines) both hold content")
    for f in files:
        if f.endswith("/CLAUDE.md") and not is_pointer(read(root / f)):
            print(f"{f} is not a pointer")
    for f in tracked_files(root):
        if matches(f, [".cursorrules", ".windsurfrules", ".cursor/rules/*",
                       ".github/copilot-instructions.md", "GEMINI.md"]):
            print(f"{f} holds tool-specific rules ({len(read(root / f).splitlines())} lines)")
    print("\nNot detectable here (read for these): contradictions between docs, "
          "claims that no longer match the code, rules nobody follows.")


def tasks(root):
    print("# Files holding tasks, plans or roadmaps (incl. .local/)")
    print("path\topen\tdone\tmatched headings")
    head_re = re.compile(r"^#{1,4}\s*(.*\b(todo|to-do|tasks?|plan|roadmap|backlog|milestones?|next steps)\b.*)$", re.I)
    rows = []
    for f in tracked_files(root, include_local=True):
        if not (is_doc(f) or f.endswith(".json")):
            continue
        t = read(root / f)
        op = len(re.findall(r"^\s*[-*]\s+\[[ PC]\]", t, re.M))
        dn = len(re.findall(r"^\s*[-*]\s+\[[xX]\]", t, re.M))
        heads = [m.group(1).strip()[:40] for m in head_re.finditer(t)][:4]
        named = matches(f, COMPETING_GLOBS)
        if op + dn >= 2 or heads or named:
            rows.append((f, op, dn, heads))
    for f, op, dn, heads in rows:
        print(f"{f}\t{op}\t{dn}\t{'; '.join(heads)}")
    print(f"\n({len(rows)} files). Read each before deciding which spec its tasks belong to.")


class Results:
    failed = False

    def line(self, cid, status, msg):
        print(f"{status:4} {cid:3} {msg}")
        if status == "FAIL":
            Results.failed = True


def is_pointer(text, target="AGENTS.md"):
    body = [l for l in text.splitlines() if l.strip() and not l.lstrip().startswith("<!--")]
    return target in text and len(body) <= 5


def check(root):
    r = Results()
    files = tracked_files(root)

    r.line("S1", "PASS" if (root / "AGENTS.md").is_file() else "FAIL", "root AGENTS.md exists")
    cm = root / "CLAUDE.md"
    if not cm.is_file():
        r.line("S2", "FAIL", "root CLAUDE.md missing")
    elif not is_pointer(read(cm)):
        r.line("S2", "FAIL", "root CLAUDE.md is not a thin pointer to AGENTS.md")
    else:
        r.line("S2", "PASS", "root CLAUDE.md is a pointer")

    design = root / "docs/project/design.md"
    dtext = read(design)
    if not design.is_file():
        r.line("S3", "FAIL", "docs/project/design.md missing")
        r.line("S4", "FAIL", "design.md sections (no file)")
        milestones = []
    else:
        r.line("S3", "PASS", "docs/project/design.md exists")
        heads = {re.sub(r"^\d+\.\s*", "", m.strip()).lower()
                 for m in re.findall(r"^##\s+(.+)$", dtext, re.M)}
        missing = [s for s in REQUIRED_DESIGN if s.lower() not in heads]
        r.line("S4", "FAIL" if missing else "PASS",
               f"design.md missing sections: {', '.join(missing)}" if missing
               else "design.md has all six sections")
        ms_lines = re.findall(r"^###\s+(.+)$", dtext.split("## Roadmap", 1)[-1], re.M) \
            if "## Roadmap" in dtext else []
        milestones, bad = [], []
        for h in ms_lines:
            m = re.fullmatch(r"MS\s+\d+\s+—\s+(.+?)\s+—\s+(.+)", h.strip())
            if m and m.group(2).strip() in STATES:
                milestones.append(m.group(1).strip())
            else:
                bad.append(h)
        r.line("S5", "FAIL" if bad or not ms_lines else "PASS",
               f"bad milestone headings: {bad}" if bad else
               ("no milestones in Roadmap" if not ms_lines else f"{len(ms_lines)} milestones well-formed"))

    r.line("S6", "PASS" if local_ignored(root) else "FAIL", ".local/ excluded from version control")
    loop = root / "docs/agents/autonomous-loop.md"
    reference = Path(__file__).resolve().parent.parent / "references/autonomous-loop.md"
    if not loop.is_file() or not reference.is_file():
        r.line("S7", "FAIL", "installed loop guidance or bundled reference missing")
    else:
        expected = re.sub(r"\A(?:<!--[^\n]*-->\n)+", "", read(reference))
        same = read(loop) == expected
        r.line("S7", "PASS" if same else "FAIL",
               "installed loop guidance matches bundled reference" if same else
               "installed loop guidance differs from bundled reference; reconcile with standards-adopt")

    inst = root / "docs/standards/agentic-project-standards.md"
    bundled = Path(__file__).resolve().parent.parent / "assets/agentic-project-standards.md"
    r.line("S15", "PASS" if inst.is_file() else "FAIL",
           "docs/standards/agentic-project-standards.md exists")
    if inst.is_file() and bundled.is_file():
        same = read(inst) == read(bundled)
        ver = lambda t: (re.search(r"^Status: (v[\d.]+)", t, re.M) or [None, "?"])[1]
        r.line("S16", "PASS" if same else "FAIL",
               "installed standards match bundled copy" if same else
               f"installed standards {ver(read(inst))} differ from bundled {ver(read(bundled))}; rerun standards-adopt to update")

    nested_bad = []
    for f in files:
        if f.endswith("/CLAUDE.md"):
            d = f.rsplit("/", 1)[0]
            if not (root / d / "AGENTS.md").is_file() or not is_pointer(read(root / f)):
                nested_bad.append(f)
    r.line("S8", "FAIL" if nested_bad else "PASS",
           f"nested CLAUDE.md not thin pointers: {nested_bad}" if nested_bad
           else "nested CLAUDE.md files are pointers")

    specs_dir = root / ".local/specs"
    spec_names = []
    if specs_dir.is_dir():
        for sd in sorted(p for p in specs_dir.iterdir() if p.is_dir()):
            spec_names.append(sd.name)
            sp = sd / "spec.md"
            if not sp.is_file():
                r.line("S9", "FAIL", f"{sd.name}: spec.md missing")
                continue
            t = read(sp)
            heads = set(re.findall(r"^##\s+(.+)$", t, re.M))
            st = re.search(r"^\*\*State:\*\*\s*(.+)$", t, re.M)
            miss = [s for s in SPEC_SECTIONS if s not in heads]
            ok = not miss and st and st.group(1).strip() in STATES
            r.line("S10", "PASS" if ok else "FAIL",
                   f"{sd.name}: sections/state ok" if ok else
                   f"{sd.name}: missing {miss or ''} {'' if st else 'State'}".strip())
            ml = re.search(r"^\*\*Milestone:\*\*\s*\[([^\]]+)\]\(([^)]*)\)", t, re.M)
            if not ml:
                r.line("S11", "FAIL", f"{sd.name}: no milestone link")
            elif milestones and ml.group(1).strip() not in milestones:
                r.line("S11", "FAIL", f"{sd.name}: milestone '{ml.group(1)}' not in Roadmap")
            elif "design.md#roadmap" not in ml.group(2):
                r.line("S11", "FAIL", f"{sd.name}: link should target /docs/project/design.md#roadmap")
            else:
                r.line("S11", "PASS", f"{sd.name}: milestone '{ml.group(1)}'")
    else:
        r.line("S9", "SKIP", "no .local/specs/ yet")

    pm = root / ".local/agent/prompt.md"
    if pm.is_file():
        m = re.search(r"\.local/specs/([^/\s)]+)/spec\.md", read(pm))
        ok = bool(m) and (specs_dir / m.group(1) / "spec.md").is_file()
        r.line("S12", "PASS" if ok else "FAIL",
               f"prompt.md names spec '{m.group(1)}'" if ok else "prompt.md does not name an existing spec")
    else:
        r.line("S12", "SKIP", "no prompt.md yet")

    leaks = []
    for f in files:
        if f.endswith(".md") and not f.startswith(".local/"):
            if re.search(r"\(\S*\.local/[^)]*\)", read(root / f)):
                leaks.append(f)
    r.line("S13", "FAIL" if leaks else "PASS",
           f"durable docs link into .local/: {leaks}" if leaks else "no durable doc links into .local/")

    comp = [f for f in files if matches(f, COMPETING_GLOBS) and is_doc(f)
            and not f.startswith(("docs/project/", ".local/")) and not f.endswith(("package.json", "tsconfig.json"))]
    r.line("S14", "WARN" if comp else "PASS",
           f"possible competing structures: {comp}" if comp else "no competing structures found")

    print("\nManual checks remain: see references/conformance.md")
    sys.exit(1 if Results.failed else 0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("repo", nargs="?", default=".")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--inventory", action="store_true")
    g.add_argument("--problems", action="store_true")
    g.add_argument("--tasks", action="store_true")
    g.add_argument("--check", action="store_true")
    a = ap.parse_args()
    root = Path(a.repo).resolve()
    if not root.is_dir():
        sys.exit(f"not a directory: {root}")
    if a.inventory:
        inventory(root)
    elif a.problems:
        problems(root)
    elif a.tasks:
        tasks(root)
    else:
        check(root)


main()
