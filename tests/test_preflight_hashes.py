import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import preflight  # noqa: E402


def _head() -> str:
    return subprocess.run(
        ["git", "rev-parse", "HEAD"], capture_output=True, text=True, check=True
    ).stdout.strip()


def test_prefix_that_disagrees_with_full_sha_fails(tmp_path):
    sha = _head()
    wrong = sha[:7] + ("0" if sha[7] != "0" else "1") + sha[8:12]
    tex = tmp_path / "main.tex"
    tex.write_text(f"main {sha}; short form {wrong}\n")
    bad, _ = preflight.check_report_hashes(tex)
    assert len(bad) == 1 and wrong in bad[0]


def test_consistent_prefix_and_existing_commit_pass(tmp_path):
    sha = _head()
    tex = tmp_path / "main.tex"
    tex.write_text(f"main {sha}; short form {sha[:12]}\nSHA-256 3c6c644e\n")
    bad, unverified = preflight.check_report_hashes(tex)
    assert bad == [] and unverified == []


def test_absent_commit_is_unverified_not_failed(tmp_path):
    tex = tmp_path / "main.tex"
    tex.write_text("raw-archive " + "ab" * 20 + "\n")
    bad, unverified = preflight.check_report_hashes(tex)
    assert bad == [] and len(unverified) == 1


def test_lone_wrong_short_hash_is_reported(tmp_path):
    tex = tmp_path / "main.tex"
    tex.write_text("raw-archive 5c33ec394026\nnumbers.tex SHA-256 3c6c644e\n")
    bad, unverified = preflight.check_report_hashes(tex)
    assert bad == [] and unverified == [f"{tex}: commit 5c33ec394026 not present locally"]
