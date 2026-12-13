"""Pre-execution checks: the machine-checkable part of docs/research_rules.md section 4 (rule R3).

  python scripts/preflight.py            # all checks
  python scripts/preflight.py --ci       # in GitHub Actions (lint and tests run as their own steps)

Checks (each comes from a past error, see docs/lessons_learned.md):
  defaults  no function in src/ or the analysis scripts has a numeric DEFAULT for a scientific
            parameter (alpha, theta, cell_frac, composite_frac, readmit_frac)          (L13, A42)
  sources   every source in configs/sources.json was fetched and contains >= 1 of its keywords;
            the ones that do not are listed as UNVERIFIED (they may not support any conclusion) (R1)
  results   no committed run result has an unexplained endpoint mismatch, and no run result
            carries the removed per-batch admission fields (theta/alpha)                (A29, A42)
  terms     no vague evaluative wording without a number in paper-bound documents      (R6)
  secrets   no tracked or staged file contains a private key                            (security)
  report hashes  commit hashes in report_tt2/main.tex agree with each other and exist  (A170)
  lint/test ruff check, ruff format --check, pytest (skipped with --ci: separate CI steps)
Exit code 1 if any check fails; UNVERIFIED sources are reported, not failures (they are tracked
in docs/research_rules.md section 5)."""

from __future__ import annotations

import ast
import json
import re
import subprocess
import sys
from pathlib import Path

SCIENTIFIC = {"alpha", "theta", "cell_frac", "composite_frac", "readmit_frac", "alpha_cell"}
ANALYSIS = [
    "scripts/analyze_g1_final.py",
    "scripts/rq1_mini.py",
    "scripts/verify_methods.py",
    "scripts/make_e1_extension.py",
    "scripts/make_e2_selection.py",
    "scripts/combine_runs.py",
]


def check_defaults() -> list[str]:
    bad = []
    files = sorted(Path("src/gatekeeper").glob("*.py")) + [Path(f) for f in ANALYSIS]
    for f in files:
        tree = ast.parse(f.read_text())
        for node in ast.walk(tree):
            if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            a = node.args
            pos = a.posonlyargs + a.args
            pairs = list(zip(pos[len(pos) - len(a.defaults) :], a.defaults, strict=True))
            pairs += [(k, d) for k, d in zip(a.kwonlyargs, a.kw_defaults, strict=True) if d]
            for arg, d in pairs:
                if (
                    arg.arg in SCIENTIFIC
                    and isinstance(d, ast.Constant)
                    and isinstance(d.value, (int, float))
                    and not isinstance(d.value, bool)
                ):
                    bad.append(f"{f}:{node.lineno} {node.name}({arg.arg}={d.value})")
    return bad


def check_sources() -> tuple[list[str], list[str]]:
    cfg = json.loads(Path("configs/sources.json").read_text())["sources"]
    subprocess.run(["git", "fetch", "-q", "origin", "sources-snapshots"], check=False)
    try:
        names = set(
            subprocess.check_output(
                ["git", "ls-tree", "--name-only", "-r", "origin/sources-snapshots"], text=True
            ).split()
        )
    except subprocess.CalledProcessError:
        return [], ["sources-snapshots branch not available"]
    ok, unverified = [], []
    for s in cfg:
        f = f"data/sources/{s['id']}.json"
        if f not in names:
            unverified.append(f"{s['id']}: not fetched")
            continue
        d = json.loads(subprocess.check_output(["git", "show", f"origin/sources-snapshots:{f}"]))
        hits = [k for k, v in (d.get("excerpts") or {}).items() if v]
        if hits:
            ok.append(s["id"])
            continue
        sys.path.insert(0, str(Path(__file__).parent))
        from fetch_sources import previous_good  # noqa: PLC0415

        prev = previous_good(s["id"])
        unverified.append(
            f"{s['id']}: latest fetch has no keyword; good snapshot in history "
            f"{prev['snapshot_commit'][:7]} ({prev['url']}), restored by the next sources run (A44)"
            if prev
            else f"{s['id']}: never verified"
        )
    return ok, unverified


def run_count_problems(d: dict) -> list[str]:
    """Every agent run of an arm is scored or an infrastructure failure. A no-skill arm taken
    from an earlier run (--reuse-none, section 20 S5) has no runs here: its losses come from that
    run."""
    out = []
    for arm, u in (d.get("usage") or {}).items():
        if u.get("scored") is None:  # files older than the "scored" field (audit A16)
            continue
        if arm == "none" and d.get("reused_none") and not u.get("runs"):
            continue
        n_infra = len((d.get("infra_failures") or {}).get(arm, {}))
        if (u.get("runs") or 0) != (u.get("scored") or 0) + n_infra:
            out.append(
                f"arm {arm} runs {u.get('runs')} != scored {u.get('scored')} + infra {n_infra}"
            )
    return out


def check_results() -> list[str]:
    bad = []
    # E2 lives in results/e2: outside the E1 driver's cumulative spend (A69), checked here too
    for f in sorted([*Path("results/pilot").glob("*.json"), *Path("results/e2").glob("*.json")]):
        d = json.loads(f.read_text())
        if "instances" not in d or d.get("merged_from"):
            continue
        # every agent run of an arm is either scored or listed as an infrastructure failure: a run
        # that is neither was lost silently (e.g. a harness crash after scoring, audit A51)
        bad += [f"{f.name}: {m}" for m in run_count_problems(d)]
        if d.get("endpoint_mismatch"):
            bad.append(f"{f.name}: endpoint mismatch {d['endpoint_mismatch']}")
        # files written before A42 keep their (unused) fields: raw results are never rewritten
        if d.get("format_version", 1) >= 2 and any(
            "eprocess" in v for v in d.get("skills", {}).values()
        ):
            bad.append(f"{f.name}: per-batch admission decision present (removed, A42)")
    return bad


# Real key material only (audit A47): the PEM header WITH its dashes, and the JSON field of a
# Google service-account key file. Prose that merely names the check does not match.
SECRET_PATTERNS = ["-" * 5 + "BEGIN " + "PRIVATE KEY" + "-" * 5, '"private' + '_key":']


# Rule R6 (docs/research_rules.md): no vague evaluative wording in documents that go into the
# paper or the report. A sentence with one of these words must carry a number; comparisons
# ("nho hon", "lon nhat", "it nhat") and verbatim quotes ("...") are exempt.
VAGUE_TERMS = ["gần như", "rất", "khá", "hơi", "đáng kể", "mạnh", "yếu", "quy mô nhỏ", "quy mô lớn"]
COMPARATIVE = re.compile(r"(nhỏ|lớn|cao|thấp|nhiều|ít|mạnh|yếu)\s+(hơn|nhất)|ít nhất|nhiều nhất")
PAPER_DOCS = [
    "docs/method_check.md",
    "docs/preregistration_e1.md",
    "docs/preregistration_e2.md",
    "docs/glossary.md",
]


def check_terms(files: list[str] = PAPER_DOCS) -> list[str]:
    bad = []
    for f in files:
        for i, line in enumerate(Path(f).read_text(encoding="utf-8").splitlines(), 1):
            text = re.sub(r"\"[^\"]*\"|“[^”]*”", "", line)  # verbatim quotes are exempt
            for sent in re.split(r"(?<=[.;])\s", text):
                low = COMPARATIVE.sub("", sent.lower())
                hits = [w for w in VAGUE_TERMS if re.search(rf"(?<!\w){re.escape(w)}(?!\w)", low)]
                if hits and not re.search(r"\d", sent):
                    bad.append(f"{f}:{i} vague {hits}: {sent.strip()[:100]}")
    return bad


def check_secrets() -> list[str]:
    bad = []
    staged = subprocess.run(["git", "diff", "--cached"], capture_output=True, text=True).stdout
    for pat in SECRET_PATTERNS:
        out = subprocess.run(
            ["git", "grep", "-l", "-F", "--", pat], capture_output=True, text=True
        ).stdout
        bad += [f"tracked file contains key material ({pat!r}): {x}" for x in out.split()]
        if pat in staged:
            bad.append(f"staged changes contain key material ({pat!r})")
    return bad


def check_workflow_deps(wf_dir: Path = Path(".github/workflows")) -> list[str]:
    """A97, A103: litellm 1.106.6 imports `mcp` inside completion() when tools are passed. Every
    workflow line that pip-installs this litellm must also install `mcp` on the same line."""
    bad = []
    for f in sorted(wf_dir.glob("*.yml")):
        for n, line in enumerate(f.read_text().splitlines(), 1):
            if "pip" in line and "install" in line and "litellm==1.106.6" in line:
                if not re.search(r"(^|[\s\"'])mcp([\s\"'<>=]|$)", line.split("#")[0]):
                    bad.append(f"{f}:{n}: installs litellm 1.106.6 without mcp (A97, A103)")
    return bad


def check_bib_duplicates(
    tex: Path = Path("paper/main.tex"), bib: Path = Path("paper/refs.bib")
) -> list[str]:
    """A152: two cited keys that point to the same URL print the same reference twice."""
    if not tex.exists() or not bib.exists():
        return []
    keys = {
        k.strip() for g in re.findall(r"\\cite\{([^}]*)\}", tex.read_text()) for k in g.split(",")
    }
    url_of = {}
    for m in re.finditer(r"@\w+\{([^,]+),(.*?)\n\}", bib.read_text(), re.S):
        u = re.search(r"\\url\{([^}]*)\}", m.group(2))
        if u:
            url_of[m.group(1).strip()] = u.group(1)
    seen: dict[str, str] = {}
    bad = []
    for k in sorted(keys):
        u = url_of.get(k)
        if u and u in seen:
            bad.append(f"cited keys {seen[u]} and {k} point to the same URL {u} (A152)")
        elif u:
            seen[u] = k
    return bad


HEX = re.compile(r"\b[0-9a-f]{7,40}\b")


def check_report_hashes(tex: Path = Path("report_tt2/main.tex")) -> tuple[list[str], list[str]]:
    """A170: a commit prefix in the report disagreed with the full SHA it abbreviates
    (5c33ec394026 vs 5c33ec3963e3...). Offline part: every hex token that shares its first
    7 characters with a full 40-character SHA in the same file must be a prefix of it.
    Online part: every full SHA must name a commit of this repository; when the object is
    absent (shallow CI clone, branch not fetched) it is reported as UNVERIFIED, not failed."""
    if not tex.exists():
        return [], []
    body = tex.read_text()
    full = set(re.findall(r"\b[0-9a-f]{40}\b", body))
    bad, unverified = [], []
    for tok in sorted(set(HEX.findall(body)) - full):
        for sha in full:
            if tok[:7] == sha[:7] and not sha.startswith(tok):
                bad.append(f"{tex}: {tok} shares a prefix with {sha} but differs (A170)")
    # short forms of 8+ characters are commits of this repository too (registry table, text),
    # except file digests, which the report always labels SHA-256 on the same line
    short = {
        t
        for line in body.splitlines()
        if "SHA-256" not in line and "SHA256" not in line
        for t in re.findall(r"\b[0-9a-f]{8,39}\b", line)
        if re.search("[a-f]", t) and re.search("[0-9]", t)
    }
    for sha in sorted(full | short):
        r = subprocess.run(
            ["git", "cat-file", "-e", f"{sha}^{{commit}}"], capture_output=True, check=False
        )
        if r.returncode != 0:
            unverified.append(f"{tex}: commit {sha} not present locally")
    return bad, unverified


# EASE 2027 rules machine-checkable on the source (docs/ease_writing_rules.md, R-98)
EASE_CLASS = r"\documentclass[sigconf,review,anonymous]{acmart}"
EASE_CONF = (
    r"\acmConference[EASE 2027]{The 31st International Conference on Evaluation and Assessment"
    r" in Software Engineering}{15--18 June, 2027}{Hanoi, Vietnam}"
)
FIRST_PERSON_PRIOR = re.compile(
    r"\b(our|my) (own )?(previous|prior|earlier|past) (work|paper|study|studies|papers)\b", re.I
)


def _remote_parts() -> tuple[str, str] | None:
    r = subprocess.run(
        ["git", "remote", "get-url", "origin"], capture_output=True, text=True, check=False
    )
    m = re.search(r"(?:github\.com[/:]|/git/)([^/]+)/([^/\s]+?)(?:\.git)?\s*$", r.stdout)
    return (m.group(1), m.group(2)) if m else None


def repo_owner() -> str | None:
    parts = _remote_parts()
    return parts[0] if parts else None


def repo_name() -> str | None:
    parts = _remote_parts()
    return parts[1] if parts else None


def check_ease(
    tex: Path = Path("paper/main.tex"), owner: str | None = None, repo: str | None = None
) -> list[str]:
    """E-F4, E-F5, E-O2, E-A1..E-A3 of docs/ease_writing_rules.md."""
    if not tex.exists():
        return []
    src = tex.read_text()
    body = "\n".join(re.sub(r"(?<!\\)%.*", "", line) for line in src.splitlines())
    bad = []
    if EASE_CLASS not in body.splitlines():
        bad.append(f"E-F4: no line equal to {EASE_CLASS}")
    if EASE_CONF not in body.splitlines():
        bad.append("E-F5: the \\acmConference line differs from the call for papers")
    concl = body.find("\\section{Conclusion}")
    da = body.find("\\section*{Data Availability}")
    bib = body.find("\\bibliography{")
    if da < 0:
        bad.append("E-O2: no section named Data Availability")
    elif concl < 0 or not (concl < da) or (bib >= 0 and da > bib):
        bad.append(
            "E-O2: Data Availability must follow the Conclusion (and precede the references)"
        )
    for cmd in ("\\author{", "\\affiliation{", "\\email{", "\\begin{acks}"):
        if cmd in body:
            bad.append(f"E-A1: {cmd} in an anonymous submission")
    if re.search(r"\bthe author\b(?!s)", body):
        bad.append("E-A1: 'the author' (singular) reveals the number of authors; write 'an author'")
    m = FIRST_PERSON_PRIOR.search(body)
    if m:
        bad.append(f"E-A2: first-person reference to prior work: '{m.group(0)}'")
    owner = owner if owner is not None else repo_owner()
    if owner and owner.lower() in body.lower():
        bad.append("E-A3: the repository owner's account name appears in the paper")
    # A160: a method named like the authors' repositories (one of them public) is a search key
    repo = repo if repo is not None else repo_name()
    if repo and re.search(rf"\b{re.escape(repo)}\b", body, re.I):
        bad.append(f"E-A3: the repository name '{repo}' appears in the paper (a search key)")
    return bad


def run(cmd: list[str]) -> bool:
    return subprocess.run(cmd, check=False).returncode == 0


def main() -> int:
    ci = "--ci" in sys.argv
    failures: list[str] = []
    d = check_defaults()
    print(f"[defaults] {'ok' if not d else 'FAIL'}")
    failures += d
    r = check_results()
    print(f"[results] {'ok' if not r else 'FAIL'}")
    failures += r
    t = check_terms()
    print(f"[terms] {'ok' if not t else 'FAIL'}")
    failures += t
    w = check_workflow_deps()
    print(f"[workflow deps] {'ok' if not w else 'FAIL'}")
    failures += w
    bd = check_bib_duplicates()
    print(f"[bib duplicates] {'ok' if not bd else 'FAIL'}")
    failures += bd
    ea = check_ease()
    print(f"[ease] {'ok' if not ea else 'FAIL'}")
    failures += ea
    rh, rh_unverified = check_report_hashes()
    print(f"[report hashes] {'ok' if not rh else 'FAIL'}; {len(rh_unverified)} UNVERIFIED")
    for u in rh_unverified:
        print(f"    - {u}")
    failures += rh
    s = check_secrets()
    print(f"[secrets] {'ok' if not s else 'FAIL'}")
    failures += s
    ok, unverified = check_sources()
    print(
        f"[sources] {len(ok)} verified; {len(unverified)} UNVERIFIED (may support no conclusion):"
    )
    for u in unverified:
        print(f"    - {u}")
    if not ci:
        for name, cmd in [
            ("ruff", ["ruff", "check", "."]),
            ("format", ["ruff", "format", "--check", "."]),
            ("pytest", [sys.executable, "-m", "pytest", "-q"]),
        ]:
            good = run(cmd)
            print(f"[{name}] {'ok' if good else 'FAIL'}")
            if not good:
                failures.append(name)
    for f in failures:
        print("FAIL:", f)
    print("preflight:", "PASS" if not failures else "FAIL")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
