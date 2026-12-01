"""R-112 (A166): the manifest lists run files only, never itself or label lists."""

import json
import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "package_manifest.py"


def test_only_task_run_files(tmp_path: Path) -> None:
    res = tmp_path / "results"
    res.mkdir()
    (res / "a.json").write_text(
        json.dumps({"model": "m", "seed": 1, "runs": [{"instance_id": "t1"}]})
    )
    (res / "labels.json").write_text(json.dumps({"runs": ["g2-e2-s41"]}))
    out = res / "package_manifest.json"
    out.write_text(json.dumps({"runs": [{"file": "x"}], "skills": []}))
    (tmp_path / "docs" / "skills").mkdir(parents=True)
    subprocess.run([sys.executable, str(SCRIPT), "--out", str(out)], cwd=tmp_path, check=True)
    files = [r["file"] for r in json.loads(out.read_text())["runs"]]
    assert files == ["results/a.json"]
