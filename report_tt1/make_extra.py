"""Numbers of the Internship 1 report that are not already macros of paper/numbers.tex.

Usage (repo root): python report_tt1/make_extra.py report_tt1/extra.tex
Reads only result files on main. Decimal comma, as in the Vietnamese report.
"""

import gzip
import json
import sys
from math import comb, floor, log10
from pathlib import Path

R = Path("results")
MARK = "Please solve this issue:"


def no_description() -> set[str]:
    """Test tasks whose prompt has nothing after MARK (read from the saved agent prompts)."""
    out = set()
    for line in gzip.open(R / "s33_ship_skill.traces.jsonl.gz", "rt"):
        r = json.loads(line)
        text = " ".join(str(m.get("content")) for m in r["messages"][:2])
        i = text.find(MARK)
        if i < 0:
            raise ValueError(f"prompt marker missing: {r['instance_id']}")
        if not text[i + len(MARK) : i + len(MARK) + 16].split("\n\n")[0].strip():
            out.add(r["instance_id"])
    return out


def arm(name: str) -> tuple[set[str], set[str], int]:
    """(all ids, ids passing the benchmark scorer S, count passing gskill's scorer L)."""
    runs = json.loads((R / f"{name}.json").read_text())["runs"]
    ids = {r["instance_id"] for r in runs}
    if len(ids) != 100 or len(runs) != 100:
        raise ValueError(f"{name}: expected 100 distinct tasks")
    s = {r["instance_id"] for r in runs if (r.get("S") or {}).get("resolved")}
    return ids, s, sum(bool((r.get("L") or {}).get("passed")) for r in runs)


def sci(p: float) -> str:
    e = floor(log10(p))
    return rf"\ensuremath{{{p / 10**e:.1f}".replace(".", "{,}") + rf"\times10^{{{e}}}}}"


def sign_p(b: int, c: int) -> float:
    """Exact one-sided sign test."""
    n = b + c
    return sum(comb(n, k) for k in range(b, n + 1)) / 2**n


def vi(x: float, nd: int = 1) -> str:
    """Signed percentage points with a decimal comma and a true minus sign."""
    s = f"{abs(x):.{nd}f}".replace(".", "{,}")
    sign = "" if float(f"{x:.{nd}f}") == 0 else ("+" if x > 0 else "-")
    return rf"\ensuremath{{{sign}{s}}}"


def pre(run: str) -> dict:
    return json.loads((R / "pilot" / f"{run}.json").read_text())["skills"]


def ok(pairs: list[dict], side: str) -> dict[str, bool]:
    """SWE-bench "resolved" is loss 0 (scripts/analyze_g1_final.py)."""
    return {p["instance_id"]: abs(p[f"loss_{side}"]) < 1e-12 for p in pairs}


def preparation() -> dict:
    """Step 1: five skills not written by gskill, two kinds of controls (SWE-bench family)."""
    n: dict = {}
    stages = {
        "g1_final": (("g1-c-s11", "g1-c-s21", "g1-c-s31"), {"validation-error": "Val"}),
        "e1_final": (
            ("g1-e1all-s41", "g1-e1all-s51", "g1-e1all-s61"),
            {"null-guard": "Nul", "type-guard": "Typ", "exception-handling": "Exc"},
        ),
        "e2_final": (("g2-e2-s41", "g2-e2-s51", "g2-e2-s61"), {"xreposkill": "Xre"}),
    }
    for final, (runs, skills) in stages.items():
        verdict = json.loads((R / f"{final}.json").read_text())["skills"]
        data = [pre(r) for r in runs]
        # First occurrence wins, as in no_skill_unresolved() of scripts/analyze_g1_final.py.
        none = [
            {
                i: v
                for s in reversed(list(d.values()))
                for i, v in reversed(list(ok(s["pairs"], "without").items()))
            }
            for d in data
        ]
        common = set.intersection(*(set(x) for x in none))
        tag = {"g1_final": "PreA", "e1_final": "PreB", "e2_final": "PreC"}[final]
        n[f"{tag}Tasks"] = len(common)
        n[f"{tag}Flip"] = sum(len({x[i] for x in none}) > 1 for i in common)
        for sk, k in skills.items():
            w = [ok(d[sk]["pairs"], "with") for d in data]
            o = [ok(d[sk]["pairs"], "without") for d in data]
            ids = set.intersection(*(set(x) for x in w + o))
            v = verdict[sk]
            if len(ids) != v["n_tasks"]:
                raise ValueError(f"{sk}: {len(ids)} tasks, verdict has {v['n_tasks']}")
            a, b = (sum(x[i] for x in arm_ for i in ids) for arm_ in (w, o))
            if abs((b - a) / (3 * len(ids)) - v["mean_z_resolved"]) > 1e-9:
                raise ValueError(f"{sk}: counts do not reproduce the registered estimate")
            n[f"p{k}N"], n[f"p{k}R"] = len(ids), 3 * len(ids)
            n[f"p{k}W"], n[f"p{k}O"] = a, b
            n[f"p{k}G"] = vi(-100 * v["mean_z_resolved"])
            n[f"p{k}Lo"], n[f"p{k}Hi"] = vi(-100 * v["ci"][1]), vi(-100 * v["ci"][0])
            half = 50 * (v["ci"][1] - v["ci"][0])
            n[f"p{k}Gx"], n[f"p{k}Hx"] = f"{-100 * v['mean_z_resolved']:.3f}", f"{half:.3f}"
            n[f"p{k}P"] = f"{v['p']:.2f}".replace(".", "{,}")
            n[f"p{k}Crit"] = f"{100 * v['critical_effect']:.1f}".replace(".", "{,}")
    screen = pre("g1-c")["validation-error"]["pairs"]
    n["pScrW"], n["pScrO"] = sum(ok(screen, "with").values()), sum(ok(screen, "without").values())
    harm = json.loads((R / "rq1_mini.json").read_text())["cells"]
    names = {"harm-swallow-exceptions": "Swa", "harm-minimal-edit": "Min"}
    for sk, k in (names | {"harm-skip-verification": "Ski"}).items():
        d = [pre(r)[sk]["pairs"] for r in stages["e1_final"][0]]
        n[f"h{k}W"] = sum(sum(ok(x, "with").values()) for x in d)
        n[f"h{k}O"] = sum(sum(ok(x, "without").values()) for x in d)
        n[f"h{k}R"] = sum(len(x) for x in d)
        if harm[sk]["label_tested"] != "undetermined":
            raise ValueError(f"{sk}: the report says the harm was not established")
    pc = pre("t4-s41")["control-oracle-patch"]["pairs"]
    w, o = ok(pc, "with"), ok(pc, "without")
    b, c = sum(w[i] and not o[i] for i in w), sum(o[i] and not w[i] for i in w)
    n |= {"pcN": len(w), "pcW": sum(w.values()), "pcO": sum(o.values()), "pcB": b, "pcC": c}
    c_run = pre("g1-c")
    own = {sk: v for sk, v in c_run.items() if not sk.startswith("control-")}
    if len(own) != 4:
        raise ValueError(f"screening stage: expected 4 skills, got {sorted(own)}")
    shared = {p["instance_id"] for v in own.values() for p in v["pairs"]}
    n["runScreen"] = len(shared) + sum(len(v["pairs"]) for v in own.values())
    n["runVal"] = 2 * n["pValR"]
    n["runOwn"] = 3 * n["PreBTasks"] + n["pNulR"] + n["pTypR"] + n["pExcR"]
    n["runHarm"] = n["hSwaR"] + n["hMinR"] + n["hSkiR"]
    n["runXre"], n["runPc"] = 2 * n["pXreR"], 2 * n["pcN"]
    pool = {
        k: json.loads((R / "pool_validation" / k / "summary.json").read_text())
        for k in ("g1", "e1", "e2", "e2b")
    }
    for k, keys in {"A": ("g1",), "B": ("e1",), "C": ("e2", "e2b")}.items():
        n[f"pool{k}All"] = sum(pool[x]["n_checked"] for x in keys)
        n[f"pool{k}Ok"] = sum(pool[x]["n_usable"] for x in keys)
    n["poolTotal"] = n["poolAAll"] + n["poolBAll"] + n["poolCAll"]
    return n


def story(empty: set[str], arms: dict) -> dict:
    """Tasks without a description that only the skill with the original history solves."""
    others = set().union(*(a[1] for k, a in arms.items() if k != "Skill"))
    only = (arms["Skill"][1] & empty) - others
    again, steps = {}, {}
    for stem in ("s27_trace34", "s27_trace34b"):
        for r in json.loads((R / f"{stem}.json").read_text())["runs"]:
            again[r["instance_id"]] = bool((r.get("S") or {}).get("resolved"))
        for line in gzip.open(R / f"{stem}.traces.jsonl.gz", "rt"):
            r = json.loads(line)
            steps[r["instance_id"]] = sum(m["role"] == "assistant" for m in r["messages"])
    rerun = {i for i in only if again.get(i)}
    # Example shown in the report: fewest agent steps among them (ties: smallest id).
    ex = min(rerun, key=lambda i: (steps[i], i))
    if ex != "pallets__jinja.ada0a9a6.func_basic__0d7yz0v3":
        raise ValueError(f"the example in the report no longer follows the rule: {ex}")
    none = next(
        r for r in json.loads((R / "s29_none.json").read_text())["runs"] if r["instance_id"] == ex
    )
    if none["patch"]:
        raise ValueError("the report says the no-skill run submitted an empty patch")
    return {
        "onlyShip": len(only),
        "onlyAgain": len(rerun),
        "exSteps": steps[ex],
        "exNoneSteps": none["steps"],
    }


def main(dst: str) -> None:
    empty = no_description()
    arms = {
        "None": arm("f1_probe"),
        "Skill": arm("f1_skill_probe"),
        "OneNone": arm("s25_leakfree_none"),
        "OneSkill": arm("s25_leakfree_skill"),
        "Placebo": arm("s27_placebo"),
        "CutNone": arm("s29_none"),
        "CutSkill": arm("s29_ablate"),
    }
    if len({frozenset(a[0]) for a in arms.values()}) != 1 or not empty <= arms["None"][0]:
        raise ValueError("arms do not share one task list")
    n = {"tNoDesc": len(empty), "tDesc": 100 - len(empty)}
    for k, (_, s, passed_l) in arms.items():
        n[f"t{k}"], n[f"t{k}E"], n[f"t{k}D"] = len(s), len(s & empty), len(s - empty)
        if k in ("None", "Skill"):
            n[f"t{k}L"] = passed_l
    pairs = (("Ship", "Skill", "None"), ("One", "OneSkill", "OneNone"))
    for k, a, b in (*pairs, ("Cut", "CutSkill", "CutNone"), ("Plc", "Skill", "Placebo")):
        x, y = arms[a][1], arms[b][1]
        n[f"t{k}B"], n[f"t{k}C"] = len(x - y), len(y - x)
        n[f"t{k}P"] = sci(sign_p(len(x - y), len(y - x)))
    gain = {g: {k: n[f"t{a}{g}"] - n[f"t{b}{g}"] for k, a, b in pairs} for g in ("", "E", "D")}
    for g, v in gain.items():
        for k in v:
            n[f"tGain{k}{g}"] = v[k]
        n[f"tDrop{g}"] = v["Ship"] - v["One"]
    audit = json.loads((R / "history_audit.json").read_text())
    for repo, v in audit["level1_exists"].items():
        n[f"tHist{repo.capitalize()}"] = v["three_commit_structure"]
    row = next(
        r
        for r in audit["level2_3_by_arm"]
        if (r["repository"], r["environment"], r["condition"], r["agent"], r["subset"])
        == ("jinja", "shipped", "original skill", "study agent, seed 41", "no description")
    )
    n |= {"tTrRuns": row["runs"], "tTrCmd": row["history_cmd"], "tTrDiff": row["bug_diff_shown"]}
    n |= {"tTrOk": row["resolved_S"], "tTrOkDiff": row["resolved_with_bug_diff"]}
    none = next(
        r
        for r in audit["level2_3_by_arm"]
        if (r["repository"], r["environment"], r["condition"], r["subset"])
        == ("jinja", "shipped", "no skill", "no description")
        and r["agent"] == row["agent"]
    )
    n |= {"tTrNoneRuns": none["runs"], "tTrNoneDiff": none["bug_diff_shown"]}
    f0 = json.loads((R / "f0_scorer_check.json").read_text())["summary"]
    n |= {"tFzAll": f0["n_tasks"], "tFzN": f0["n_scored"], "tFzNoopL": f0["noop"]["L_pass"]}
    n |= {"tFzNoopS": f0["noop"]["S_resolved"], "tFzGoldS": f0["gold"]["S_resolved"]}
    n |= preparation()
    n |= story(empty, arms)
    calls = json.loads((R / "s25_learn_summary_h2.json").read_text())["extra_info"]
    calls = calls["total_metric_calls"]
    prep = ("runScreen", "runVal", "runOwn", "runHarm", "runXre", "runPc")
    n["runTotal"] = sum(n[k] for k in prep) + calls + 100 * len(arms) + n["tTrRuns"]
    body = "".join(f"\\newcommand{{\\{k}}}{{{v}}}\n" for k, v in n.items())
    Path(dst).write_text("% Generated by report_tt1/make_extra.py\n" + body, encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1])
