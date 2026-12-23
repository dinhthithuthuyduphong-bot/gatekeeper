from scripts.check_squash_objects import leak_free_sh, parse

GOOD = (
    "subjects=x|\nbefore hist=4/4 fix=1/1 test=2/2\ncommits=1 refs=1 remotes=0\n"
    "after hist=0/4 fix=0/1 test=0/2\nunreachable=0 reflog=0\ncopies=0\n"
)


def test_parse_counts_objects():
    r = parse("t", GOOD)
    assert r["before"] == {"readable": 7, "recorded": 7}
    assert r["after"] == {"readable": 0, "recorded": 7}
    assert (r["unreachable"], r["reflog"], r["copies"]) == (0, 0, 0)


def test_parse_reports_a_surviving_object():
    assert parse("t", GOOD.replace("after hist=0/4", "after hist=1/4"))["after"]["readable"] == 1


def test_missing_output_is_an_error_not_a_pass():
    assert "error" in parse("t", "NOBRANCH\n")
    assert "error" in parse("t", GOOD.replace("copies=0\n", ""))


def test_rewrite_is_the_one_of_the_experiment():
    sh = leak_free_sh()
    assert "reflog expire --expire=now --all" in sh and "gc -q --prune=now" in sh
