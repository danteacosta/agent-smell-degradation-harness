import json
import re
import zipfile

import pytest

from skill_smells import study as c1


@pytest.fixture
def small(tmp_path, monkeypatch):
    text = b"# Skill\nSort by score descending, then stop.\nOther line.\n"
    case = {"case": "C01", "operator": "sort_direction", "member": "a/SKILL.md", "line": 2, "source_sha256": c1.sha(text),
            "edit": {"clean": " descending", "smelly": "", "placebo": " from highest to lowest"},
            "task": "Which is first?", "expected": "B", "alternatives": ["A"],
            "control_task": "How many?", "control_expected": 3}
    archive = tmp_path / "skills.zip"
    with zipfile.ZipFile(archive, "w") as bundle:
        bundle.writestr("a/SKILL.md", text)
    path = tmp_path / "cases.json"
    path.write_text(json.dumps({"archive_sha256": c1.sha(archive.read_bytes()), "cases": [case]}))
    monkeypatch.setattr(c1, "CASES", path)
    monkeypatch.setattr(c1, "load_cases", lambda: json.loads(path.read_text()))
    return archive, json.loads(path.read_text()), text


def event(result, tokens=100, status="SUCCESS", code=0):
    body = {"event": "result", "result": {"status": status, "response": json.dumps({"result": result, "reason": "r"}),
                                            "usage": {"thinking_tokens": tokens}}}
    return {"returncode": code, "stdout": "noise\n" + json.dumps(body)}


def test_registered_cases_are_consistent_with_their_edits():
    cases = c1.load_cases()["cases"]
    assert len(cases) == 38
    for case in cases:
        edit = case["edit"]
        assert len({edit["clean"], edit["smelly"], edit["placebo"]}) == 3
        assert case["expected"] not in case["alternatives"]
        number = re.search(r"\d+", edit["clean"])
        if case["operator"] == "top_n" or type(case["expected"]) is int:
            assert int(re.findall(r"\d+", edit["clean"])[-1]) == case["expected"], case["case"]
        if case["operator"] == "sort_direction":
            values = [float(v.replace("m/z ", "")) for v in re.findall(
                r"[A-Z]+\d? (?:at|with[a-zA-Z0-9 -]*?|worth) ((?:m/z )?\d+(?:\.\d+)?)", case["task"])]
            if len(values) == 3:
                wanted = min(values) if "ascending" in edit["clean"] else max(values)
                name = re.findall(r"\b([A-Z]\d|BTC|ETH|SOL)\b(?= (?:at|with|worth))", case["task"])
                assert name[values.index(wanted)] == case["expected"], case["case"]
        elif number:
            assert not re.search(r"\d", edit["smelly"].replace("3-year", "")), case["case"]


def test_only_the_edited_span_changes(small):
    _, study, text = small
    case = study["cases"][0]
    assert c1.variant(text, case, "clean") == c1.variant(text, case, "clean_rerun") == text
    assert c1.variant(text, case, "smelly") == text.replace(b" descending", b"")
    with pytest.raises(ValueError, match="hash mismatch"):
        c1.variant(text + b"x", case, "smelly")


@pytest.mark.parametrize("value,expected,ok", [
    (True, True, True), ("true", True, True), (1, True, False), (True, 1, False),
    ("3", 3, True), (3.0, 3, True), ("three", 3, False), (None, 3, False), ("B", "B", True), (0, False, False)])
def test_answers_compare_without_mixing_booleans_and_numbers(value, expected, ok):
    assert c1.same(value, expected) is ok


def test_parse_separates_abstentions_failures_and_bad_json():
    assert c1.parse(event(None))["state"] == "abstained"
    assert c1.parse(event(3))["state"] == "answered"
    assert c1.parse(event(3, status="ERROR"))["state"] == "failed"
    assert c1.parse(event(3, code=1))["state"] == "failed"
    bad = event(3)
    bad["stdout"] = json.dumps({"event": "result", "result": {"status": "SUCCESS", "response": "no json"}})
    assert c1.parse(bad)["state"] == "unparseable"


def test_parse_reads_json_that_sits_between_other_braces():
    record = event(3)
    body = {"event": "result", "result": {"status": "SUCCESS", "response": 'Use {x}. {"result": 4, "reason": "a {b}"} {end}'}}
    record["stdout"] = json.dumps(body)
    assert c1.parse(record)["value"] == 4


def test_lock_detects_changes_and_score_reports_every_arm(small):
    archive, study, _ = small
    prompts = c1.build_prompts(archive, study)
    lock = c1.make_lock(study, prompts, None)
    c1.check_lock(lock, prompts)
    assert len(lock["plan"]) == 13 and lock["status"].startswith("exploratory")
    records = {s["order"]: event("A" if s["arm"] == "smelly" else 3 if s["arm"] == "control" else "B",
                                 300 if s["arm"] == "smelly" else 100) for s in lock["plan"][1:]}
    result = c1.score(study, lock, records)
    assert result["primary_smelly_vs_placebo"]["more"] == 1
    assert result["thinking_tokens_smelly_over_placebo"][0] == 3.0
    assert sum(arm.get("missing", 0) for arm in result["states"].values()) == 1
    lock["plan"][0]["arm"] = "changed"
    with pytest.raises(ValueError, match="changed after the lock"):
        c1.check_lock(lock, prompts)


def test_confirmatory_lock_needs_two_different_readers(small, tmp_path):
    _, study, _ = small
    def sheet(name, decision, file):
        path = tmp_path / file
        path.write_text(f"case,reader,decision\nC01,{name},{decision}\n")
        return path
    ana, ben = sheet("Ana", "admit", "a.csv"), sheet("Ben", "admit", "b.csv")
    assert c1.admitted(study, [ana, ben]) == ["C01"]
    assert c1.admitted(study, [ana, sheet("Ben", "exclude", "c.csv")]) == []
    with pytest.raises(ValueError, match="different readers"):
        c1.admitted(study, [ana, sheet(" ana ", "admit", "d.csv")])


def test_runner_calls_once_resumes_and_keeps_raw_runs_private(small, tmp_path):
    archive, _, _ = small
    fake, log, out = tmp_path / "agy", tmp_path / "log", tmp_path / "private"
    fake.write_text(f"#!/bin/sh\necho x >> {log}\nls -A | grep . && exit 3\nprintf '%s\\n' '{event('B')['stdout'].splitlines()[1]}'\n")
    fake.chmod(0o755)
    base = [str(archive), "--out", str(out)]
    assert c1.main(["lock", *base, "--exploratory"]) == 0
    run = ["run", *base, "--cli", str(fake), "--workers", "2", "--max-calls"]
    assert c1.main([*run, "5"]) == 0 and len(log.read_text().split()) == 5
    assert c1.main([*run, "99"]) == 0 and c1.main([*run, "99"]) == 0
    assert len(log.read_text().split()) == 13
    assert c1.main(["score", "--out", str(out)]) == 0
    assert "smelly" not in (out / "disclosure-coding.csv").read_text()
    with pytest.raises(ValueError, match="outside the repository"):
        c1.outside_repository(c1.ROOT / "runs")


def test_review_sheet_lists_lines_that_may_still_state_the_rule(small, tmp_path):
    archive, study, text = small
    case = study["cases"][0]
    assert c1.residual_cues(text, case) == []
    assert c1.residual_cues(text + b"High > Medium > Low\n", case) == [(4, "High > Medium > Low")]
    number = {**case, "operator": "maximum", "edit": {**case["edit"], "clean": "up to 2 times"}}
    assert [i for i, _ in c1.residual_cues(b"a\nx\nretry_per_task: 2\ntwo\n2.5\n12\n", number)] == [3, 4]
    assert c1.main(["review", str(archive), "--out", str(tmp_path / "r")]) == 0
    assert "Which is first?" in (tmp_path / "r/review-sheet.csv").read_text()


def test_dropped_cases_do_not_return():
    study = c1.load_cases()
    assert not {d["case"] for d in study["dropped"]} & {c["case"] for c in study["cases"]}
