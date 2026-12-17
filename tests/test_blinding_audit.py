import json

from eval.blinding_audit import audit_packets, main
from label_plane.annotation_protocol import freeze_blinded_tasks

RECORDS = [{"episode_id": f"ep-{i:03d}", "presented_text": f"The system shall export report {i}."} for i in range(10)]


def test_frozen_tasks_pass():
    tasks, _ = freeze_blinded_tasks(RECORDS, seed=3)
    assert audit_packets(tasks) == {"errors": [], "warnings": []}


def test_nested_and_extra_fields_detected():
    tasks, _ = freeze_blinded_tasks(RECORDS, seed=3)
    tasks[0]["meta"] = {"defect_family": "vague"}
    errors = audit_packets(tasks)["errors"]
    assert any("outside the blinded packet schema" in e for e in errors)
    assert any("meta.defect_family" in e for e in errors)


def test_pair_arm_in_item_id_and_duplicates():
    packets = [
        {"item_id": "p1-clean", "presented_text": "a", "rubric_version": "v", "duplicate_subset": False},
        {"item_id": "p1-clean", "presented_text": "b", "rubric_version": "v", "duplicate_subset": False},
    ]
    errors = audit_packets(packets)["errors"]
    assert any("encodes a pair arm" in e for e in errors)
    assert any("duplicate item_id" in e for e in errors)


def test_telltale_text_warns_and_empty_errors():
    packets = [{"item_id": "x1", "presented_text": "This is the defective variant.", "rubric_version": "v", "duplicate_subset": False}]
    assert audit_packets(packets)["warnings"]
    assert audit_packets([])["errors"] == ["no packets supplied"]


def test_cli_exit_codes(tmp_path, capsys):
    tasks, _ = freeze_blinded_tasks(RECORDS, seed=3)
    good = tmp_path / "ok.jsonl"
    good.write_text("\n".join(json.dumps(t) for t in tasks), encoding="utf-8")
    assert main(["--packets", str(good)]) == 0
    tasks[0]["oracle_label"] = 1
    bad = tmp_path / "bad.json"
    bad.write_text(json.dumps(tasks), encoding="utf-8")
    assert main(["--packets", str(bad)]) == 1


def test_non_string_item_ids_are_errors_not_coerced():
    good = {"item_id": "a1", "presented_text": "The system shall log out idle users."}
    for bad in (5, ["x"], {"k": 1}, True):
        report = audit_packets([{**good, "item_id": bad}])
        assert any("item_id is not a string" in e for e in report["errors"]), bad
    # None must not be stringified into the valid-looking id "None".
    report = audit_packets([{**good, "item_id": None}, {**good, "item_id": None}])
    assert any("has no item_id" in e for e in report["errors"])
    assert not any("duplicate" in e for e in report["errors"])


def test_cli_reports_unreadable_packets_instead_of_raising(tmp_path, capsys):
    bad = tmp_path / "packets.json"
    bad.write_text("{not json", encoding="utf-8")
    assert main(["--packets", str(bad)]) == 1
    assert "not valid JSON" in capsys.readouterr().out
    assert main(["--packets", str(tmp_path / "missing.json")]) == 1
