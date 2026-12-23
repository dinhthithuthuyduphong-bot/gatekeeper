"""Free check (no model call): does the one-commit rewrite really remove the answer?

For each of the 70 tasks of experiment C (section 35), in a fresh task container:
  1. record the ids of the objects that hold the answer: the commits "Initial commit" and
     "Bug Patch" with their trees, the pre-bug blobs, and the blobs of the deleted tests;
  2. run the study's own rewrite, read from scripts/f1_probe.py (LEAK_FREE_SH);
  3. try to read every recorded id with `git cat-file -e`, count unreachable objects and reflog
     entries, and look for files elsewhere in the image with the pre-bug content.
Not covered: the network, timestamps, copies stored under another file name.

usage: python scripts/check_squash_objects.py [--limit N] [--out results/squash_object_check.json]
"""

from __future__ import annotations

import argparse
import ast
import json
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IMAGE = "jyangballin/swesmith.x86_64.pallets_1776_jinja.ada0a9a6"
WORKERS = 6  # operational: containers run at the same time

PRE = r"""
ID="$1"; cd /testbed
git checkout -q "$ID" || { echo NOBRANCH; exit 0; }
echo "subjects=$(git log --format=%s | tr '\n' '|')"
for r in HEAD~2 HEAD~1; do git rev-parse $r; git rev-parse $r^{tree}; done > /tmp/hist
git diff --raw --no-abbrev HEAD~2 HEAD~1 | awk '{print $3}' > /tmp/fix
git diff --raw --no-abbrev HEAD~1 HEAD | awk '{print $3}' > /tmp/tst
git diff --name-only HEAD~2 HEAD~1 > /tmp/files
rd() { n=0; for o in $(cat $1); do git cat-file -e $o 2>/dev/null && n=$((n+1)); done
       echo $n/$(wc -l < $1); }
state() { echo "$1 hist=$(rd /tmp/hist) fix=$(rd /tmp/fix) test=$(rd /tmp/tst)"; }
state before
"""
POST = r"""
cd /testbed; state after
echo "unreachable=$(git fsck --unreachable --no-reflogs 2>/dev/null | wc -l)" \
     "reflog=$(git reflog --all | wc -l)"
hit=0
for f in $(cat /tmp/files); do
  for p in $(find / -name "$(basename $f)" -type f -not -path '/proc/*' -not -path '/sys/*' \
             2>/dev/null); do
    grep -q "$(git hash-object $p)" /tmp/fix && hit=$((hit+1))
  done
done
echo "copies=$hit"
"""


def leak_free_sh() -> str:
    """The rewrite exactly as the experiment ran it, without importing its dependencies."""
    for node in ast.parse((ROOT / "scripts/f1_probe.py").read_text()).body:
        if isinstance(node, ast.Assign) and node.targets[0].id == "LEAK_FREE_SH":
            return ast.literal_eval(node.value)
    raise SystemExit("LEAK_FREE_SH not found in scripts/f1_probe.py")


def parse(iid: str, stdout: str) -> dict:
    rec: dict = {"instance_id": iid}
    for when in ("before", "after"):
        m = re.search(rf"^{when} hist=(\d+)/(\d+) fix=(\d+)/(\d+) test=(\d+)/(\d+)$", stdout, re.M)
        if not m:
            return rec | {"error": stdout[-300:]}
        v = [int(x) for x in m.groups()]
        rec[when] = {"readable": v[0] + v[2] + v[4], "recorded": v[1] + v[3] + v[5]}
    m = re.search(r"^unreachable=(\d+) reflog=(\d+)\ncopies=(\d+)$", stdout, re.M)
    if not m:
        return rec | {"error": stdout[-300:]}
    rec |= dict(zip(("unreachable", "reflog", "copies"), map(int, m.groups()), strict=True))
    return rec


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int)
    ap.add_argument("--out", type=Path)
    a = ap.parse_args()
    rows = json.loads((ROOT / "results/c10r_A_skill_all70.json").read_text())["runs"]
    ids = [r["instance_id"] for r in rows][: a.limit]
    script = PRE + "( " + leak_free_sh() + " ) || echo REWRITE_FAILED\n" + POST

    def one(iid: str) -> dict:
        p = subprocess.run(
            ["docker", "run", "--rm", "-i", IMAGE, "bash", "-ls", iid],
            input=script, capture_output=True, text=True,
        )  # fmt: skip
        return parse(iid, p.stdout)

    with ThreadPoolExecutor(WORKERS) as ex:
        tasks = list(ex.map(one, ids))
    good = [t for t in tasks if "error" not in t]
    summary = {
        "tasks": len(tasks),
        "errors": len(tasks) - len(good),
        "objects_recorded": sum(t["before"]["recorded"] for t in good),
        "readable_before": sum(t["before"]["readable"] for t in good),
        "readable_after": sum(t["after"]["readable"] for t in good),
        "unreachable_after": sum(t["unreachable"] for t in good),
        "reflog_after": sum(t["reflog"] for t in good),
        "same_name_copies_with_pre_bug_content": sum(t["copies"] for t in good),
    }
    digest = subprocess.run(
        ["docker", "image", "inspect", "-f", "{{index .RepoDigests 0}}", IMAGE],
        capture_output=True, text=True,
    ).stdout.strip()  # fmt: skip
    if a.out:
        a.out.write_text(
            json.dumps({"image": digest, "summary": summary, "tasks": tasks}, indent=1) + "\n"
        )
    print(json.dumps(summary, indent=1))
    return 1 if summary["errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
