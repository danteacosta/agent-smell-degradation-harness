from __future__ import annotations

from pathlib import Path

import pytest

from protocol.irr import cohens_kappa, compare_annotations, load_annotations, percent_agreement


ROOT = Path(__file__).resolve().parents[1]
ANNOTATION_DIR = ROOT / "data" / "annotation"


def test_load_annotations_reads_csv():
    rows = load_annotations(ANNOTATION_DIR / "example_ann_a.csv")
    assert len(rows) == 6
    assert rows[0]["episode_id"] == "RF-09_codegen_clean"


def test_percent_agreement_perfect():
    assert percent_agreement(["a", "b"], ["a", "b"]) == 1.0


def test_cohens_kappa_perfect():
    assert cohens_kappa(["a", "a", "b"], ["a", "a", "b"]) == 1.0


def test_compare_example_annotations():
    result = compare_annotations(
        ANNOTATION_DIR / "example_ann_a.csv",
        ANNOTATION_DIR / "example_ann_b.csv",
    )
    assert result["n_items"] == 6
    assert 0.0 <= result["mode_kappa"] <= 1.0
    assert result["mode_agreement"] == 5 / 6
    assert result["severity_agreement"] == 5 / 6


def test_load_annotations_missing_column(tmp_path):
    bad = tmp_path / "bad.csv"
    bad.write_text("episode_id,mode\nx,ok\n", encoding="utf-8")
    with pytest.raises(ValueError, match="severity"):
        load_annotations(bad)


# Krippendorff (2011), section C. The last unit is a singleton.
PUBLISHED_MISSING = [
    [1, 2, 3, 3, 2, 1, 4, 1, 2, None, None, None],
    [1, 2, 3, 3, 2, 2, 4, 1, 2, 5, None, 3],
    [None, 3, 3, 3, 2, 3, 4, 2, 2, 5, 1, None],
    [1, 2, 3, 3, 2, 4, 4, 1, 2, 5, 1, None],
]


def test_alpha_matches_published_missing_data_coincidences():
    from protocol.irr import krippendorff_alpha

    assert krippendorff_alpha(PUBLISHED_MISSING) == pytest.approx(1 - 312 / 1216)
    # Published margins: 9,13,10,5,3. Midpoints: 4.5,15.5,27,34.5,38.5.
    # Upper triangle O: 4/3,1/3,1/3,0,4/3,1/3,0,1/3,0,0.
    # Sum O*d²=1891/2; sum n_c*n_k*d²=199740; alpha=108577/133160.
    assert krippendorff_alpha(PUBLISHED_MISSING, level_of_measurement="ordinal") == pytest.approx(108577 / 133160)


def test_alpha_ignores_singletons_and_unused_ordinal_ranks():
    from protocol.irr import krippendorff_alpha

    paired = [[0, 1, 2], [0, 2, 2]]
    singletons = [paired[0] + [99], paired[1] + [None]]
    for level in ("nominal", "ordinal"):
        assert krippendorff_alpha(singletons, level_of_measurement=level) == pytest.approx(
            krippendorff_alpha(paired, level_of_measurement=level)
        )
    assert krippendorff_alpha(paired, level_of_measurement="ordinal", ordinal_order=[0, "unused", 1, 2]) == pytest.approx(
        krippendorff_alpha(paired, level_of_measurement="ordinal", ordinal_order=[0, 1, 2])
    )


@pytest.mark.parametrize("data", [[], [[], []], [[None], [None]], [[1, None], [None, 2]], [[1, 1], [1, 1]]])
def test_alpha_is_undefined_without_pairable_variation(data):
    from protocol.irr import krippendorff_alpha

    with pytest.raises(ValueError, match="undefined"):
        krippendorff_alpha(data)


@pytest.mark.parametrize("alpha", [float("nan"), float("inf"), -float("inf"), 1.1, -1.1])
def test_decision_rejects_invalid_estimates(alpha):
    from protocol.irr import irr_decision

    with pytest.raises(ValueError, match="alpha"):
        irr_decision(alpha)


def test_bootstrap_reports_degenerate_draws_without_replacing_them():
    from protocol.irr import bootstrap_krippendorff_alpha

    # Only draws with both distinct, unanimously coded units are estimable.
    result = bootstrap_krippendorff_alpha([[0, 1], [0, 1]], n_bootstrap=100, seed=7)
    assert result["n_bootstrap"] == 100
    assert 0 < result["n_undefined"] < 100
    assert result["n_valid"] + result["n_undefined"] == 100
    assert result["lower"] == result["upper"] == 1.0


def test_bootstrap_can_report_no_estimable_draws():
    from protocol.irr import bootstrap_krippendorff_alpha

    result = bootstrap_krippendorff_alpha([[0, 1], [0, 1]], n_bootstrap=1, seed=0)
    assert result["n_valid"] == 0
    assert result["n_undefined"] == 1
    assert result["lower"] is None and result["upper"] is None


def test_ordinal_order_rejects_duplicate_labels():
    from protocol.irr import krippendorff_alpha

    with pytest.raises(ValueError, match="unique"):
        krippendorff_alpha([[0, 1], [0, 1]], level_of_measurement="ordinal", ordinal_order=[0, 1, 0])


def test_item_mapping_preserves_non_string_annotator_keys():
    from protocol.irr import krippendorff_alpha

    assert krippendorff_alpha({"a": {1: 0, 2: 0}, "b": {1: 1, 2: 1}}) == 1.0


def test_unequal_rater_counts_weight_units_by_pairable_values():
    from protocol.irr import krippendorff_alpha

    # Units [a,a,b] and [b,b]: weighted upper coincidence disagreement=1,
    # five pairable values, n_a*n_b=6; alpha=1-4/6.
    assert krippendorff_alpha([["a", "b"], ["a", "b"], ["b", None]]) == pytest.approx(1 / 3)


def test_alpha_is_invariant_to_rater_and_unit_permutation():
    from protocol.irr import krippendorff_alpha

    permuted = [list(reversed(row)) for row in reversed(PUBLISHED_MISSING)]
    for level in ("nominal", "ordinal"):
        assert krippendorff_alpha(permuted, level_of_measurement=level) == pytest.approx(
            krippendorff_alpha(PUBLISHED_MISSING, level_of_measurement=level)
        )


def test_alpha_preserves_negative_agreement_and_decision_thresholds():
    from protocol.irr import irr_decision, krippendorff_alpha

    assert krippendorff_alpha([[0, 0], [1, 1]]) == -0.5
    assert irr_decision(-1).claim_narrowing_required
    assert irr_decision(0.60).status == "adjudicate_before_confirmatory_claim"
    assert irr_decision(0.70).status == "acceptable"


def test_bootstrap_does_not_hide_invalid_ordinal_configuration():
    from protocol.irr import bootstrap_krippendorff_alpha

    with pytest.raises(ValueError, match="include"):
        bootstrap_krippendorff_alpha([[0, 1], [0, 1]], level_of_measurement="ordinal", ordinal_order=[0])


@pytest.mark.parametrize("body", [
    "x,ok,low\nx,bad,high\n", "x,ok,low\nx,ok,low\n",
    "x,ok\n", "x,,low\n", "x,ok,   \n", " ,ok,low\n",
])
def test_annotation_csv_rejects_ambiguous_or_missing_judgments(tmp_path, body):
    path = tmp_path / "annotations.csv"
    path.write_text("episode_id,mode,severity\n" + body, encoding="utf-8")
    with pytest.raises(ValueError, match="duplicate|blank|missing"):
        compare_annotations(path, path)


@pytest.mark.parametrize("second_label", ["a", "b"])
def test_human_annotations_do_not_silently_overwrite_duplicate_judgments(second_label):
    from types import SimpleNamespace
    from protocol.irr import krippendorff_alpha

    rows = [
        SimpleNamespace(item_id="x", annotator_id="r", label="a"),
        SimpleNamespace(item_id="x", annotator_id="r", label=second_label),
        SimpleNamespace(item_id="x", annotator_id="s", label="b"),
        SimpleNamespace(item_id="y", annotator_id="r", label="a"),
        SimpleNamespace(item_id="y", annotator_id="s", label="a"),
    ]
    with pytest.raises(ValueError, match="duplicate"):
        krippendorff_alpha(rows)


def test_scale_offset_is_judged_by_declared_measurement_level():
    """A one-step scale-usage offset leaves ranks intact.

    Nominal alpha then reads as chance-level or worse, as in graded-rubric
    studies reporting near-zero Fleiss kappa despite shared direction, while
    ordinal alpha stays acceptable. The rubric must therefore declare the level
    before agreement is computed; the verdict must not be chosen afterwards.
    """
    from protocol.irr import evaluate_primary_irr, irr_decision, krippendorff_alpha

    rater_a = [1, 2, 3, 4, 5, 1, 2, 3, 4, 5, 1, 3]
    rater_b = [min(value + 1, 5) for value in rater_a]

    nominal = krippendorff_alpha([rater_a, rater_b])
    ordinal = krippendorff_alpha([rater_a, rater_b], level_of_measurement="ordinal")

    assert nominal < 0.0
    assert ordinal >= 0.70
    assert irr_decision(nominal).claim_narrowing_required
    assert irr_decision(ordinal).status == "acceptable"

    policy = {
        "statistic": "krippendorff_alpha",
        "level_of_measurement": "ordinal",
        "ordinal_order": [1, 2, 3, 4, 5],
        "bootstrap_replicates": 100,
        "bootstrap_seed": 7,
        "target": 0.70,
        "adjudication_threshold": 0.60,
    }
    frozen_result = evaluate_primary_irr([rater_a, rater_b], policy)
    assert frozen_result["level_of_measurement"] == "ordinal"
    assert frozen_result["ordinal_order"] == [1, 2, 3, 4, 5]
    assert frozen_result["decision"] == "acceptable"


def test_primary_irr_policy_rejects_post_hoc_measurement_level_choice():
    from protocol.irr import validate_primary_irr_policy

    ambiguous = {
        "statistic": "krippendorff_alpha",
        "ordinal_order": ["clean", "minor", "moderate", "severe"],
        "bootstrap_replicates": 2000,
        "bootstrap_seed": 0,
        "target": 0.70,
        "adjudication_threshold": 0.60,
    }
    with pytest.raises(ValueError, match="level_of_measurement"):
        validate_primary_irr_policy(ambiguous)


@pytest.mark.parametrize("column", ["episode_id", "mode", "severity", "notes"])
@pytest.mark.parametrize("conflicting", [False, True])
def test_annotation_csv_rejects_duplicate_headers(tmp_path, column, conflicting):
    import csv

    path = tmp_path / "annotations.csv"
    values = {"episode_id": "e-1", "mode": "preserved", "severity": "none", "notes": "original"}
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow([*values, column])
        writer.writerow([*values.values(), "replacement" if conflicting else values[column]])
    with pytest.raises(ValueError, match="duplicate.*column"):
        load_annotations(path)


def test_duplicate_header_cannot_manufacture_perfect_agreement(tmp_path):
    first = tmp_path / "first.csv"
    second = tmp_path / "second.csv"
    first.write_text(
        "episode_id,mode,severity,mode\ne-1,lost,none,preserved\ne-2,preserved,severe,lost\n",
        encoding="utf-8",
    )
    second.write_text("episode_id,mode,severity\ne-1,preserved,none\ne-2,lost,severe\n", encoding="utf-8")
    with pytest.raises(ValueError, match="duplicate.*column"):
        compare_annotations(first, second)


def test_annotation_csv_preserves_unique_reordered_headers_and_quoted_values(tmp_path):
    path = tmp_path / "annotations.csv"
    path.write_text(
        'notes,severity,episode_id,mode\n"quoted, note",none,"épisode,1",preserved\n'
        'reviewed,severe,épisode-2,lost\n', encoding="utf-8",
    )
    assert load_annotations(path) == [
        {"episode_id": "épisode,1", "mode": "preserved", "severity": "none"},
        {"episode_id": "épisode-2", "mode": "lost", "severity": "severe"},
    ]
    result = compare_annotations(path, path)
    assert result["n_items"] == 2
    assert result["mode_agreement"] == result["severity_agreement"] == 1.0


@pytest.mark.parametrize("extra_cells", [",discarded judgment", ",", ",lost,severe"])
@pytest.mark.parametrize("entry_point", ["load", "compare"])
def test_annotation_csv_rejects_surplus_cells_before_analysis(tmp_path, extra_cells, entry_point):
    path = tmp_path / "annotations.csv"
    path.write_text(
        "episode_id,mode,severity\ne-1,preserved,none" + extra_cells + "\ne-2,lost,severe\n",
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="row 2.*column count"):
        if entry_point == "load":
            load_annotations(path)
        else:
            compare_annotations(path, path)


def test_annotation_csv_rejects_missing_optional_cell(tmp_path):
    path = tmp_path / "annotations.csv"
    path.write_text("episode_id,mode,severity,notes\ne-1,preserved,none\n", encoding="utf-8")
    with pytest.raises(ValueError, match="row 2.*column count"):
        load_annotations(path)


def test_annotation_csv_preserves_explicit_empty_optional_and_multiline_quoted_cell(tmp_path):
    path = tmp_path / "annotations.csv"
    path.write_text(
        'episode_id,mode,severity,notes\ne-1,preserved,none,\n'
        'e-2,lost,severe,"comma, and\nnewline"\n', encoding="utf-8",
    )
    assert load_annotations(path) == [
        {"episode_id": "e-1", "mode": "preserved", "severity": "none"},
        {"episode_id": "e-2", "mode": "lost", "severity": "severe"},
    ]
    assert compare_annotations(path, path)["n_items"] == 2


@pytest.mark.parametrize("unmatched_side", ["a", "b", "both"])
def test_comparison_exposes_items_excluded_from_perfect_paired_agreement(tmp_path, unmatched_side):
    first = tmp_path / "first.csv"
    second = tmp_path / "second.csv"
    common = "episode_id,mode,severity\ne-1,preserved,none\ne-2,lost,severe\n"
    first.write_text(common + ("épisode-3,lost,severe\n" if unmatched_side in {"a", "both"} else ""), encoding="utf-8")
    second.write_text(common + ("e-4,preserved,none\n" if unmatched_side in {"b", "both"} else ""), encoding="utf-8")
    result = compare_annotations(first, second)
    assert result["n_items"] == 2
    for metric in ("mode_agreement", "severity_agreement", "mode_kappa", "severity_kappa", "mode_alpha", "severity_alpha"):
        assert result[metric] == 1.0
    only_a = ["épisode-3"] if unmatched_side in {"a", "both"} else []
    only_b = ["e-4"] if unmatched_side in {"b", "both"} else []
    assert result["coverage"] == {
        "comparison_policy": "intersection_only",
        "n_items_a": 2 + len(only_a), "n_items_b": 2 + len(only_b),
        "n_union": 2 + len(only_a) + len(only_b), "n_common": 2,
        "only_in_a": only_a, "only_in_b": only_b, "same_item_inventory": False,
    }
    reverse = compare_annotations(second, first)
    assert reverse["coverage"]["only_in_a"] == only_b
    assert reverse["coverage"]["only_in_b"] == only_a
    assert {k: v for k, v in result.items() if k not in {"coverage", "input_sha256"}} == {
        k: v for k, v in reverse.items() if k not in {"coverage", "input_sha256"}
    }


def test_comparison_coverage_is_stable_for_reordered_matching_inventories(tmp_path):
    first = tmp_path / "first.csv"
    second = tmp_path / "second.csv"
    first.write_text("episode_id,mode,severity\ne-1,preserved,none\ne-2,lost,severe\n", encoding="utf-8")
    second.write_text("episode_id,mode,severity\ne-2,lost,severe\ne-1,preserved,none\n", encoding="utf-8")
    result = compare_annotations(first, second)
    assert result["coverage"] == {
        "comparison_policy": "intersection_only", "n_items_a": 2, "n_items_b": 2,
        "n_union": 2, "n_common": 2, "only_in_a": [], "only_in_b": [],
        "same_item_inventory": True,
    }
    same_file = compare_annotations(first, first)
    assert {k: v for k, v in result.items() if k != "input_sha256"} == {
        k: v for k, v in same_file.items() if k != "input_sha256"
    }


@pytest.mark.parametrize("inventory_a,inventory_b", [
    (["e-1", "e-2"], ["e-1", "e-2"]),
    (["e-1", "e-2", "e-3"], ["e-1", "e-2"]),
    (["e-1", "e-2"], ["e-1", "e-2", "e-3"]),
    (["e-1", "e-2", "e-3", "unexpected"], ["e-1", "e-2", "e-3"]),
])
def test_expected_double_coded_inventory_rejects_incomplete_or_unplanned_items(tmp_path, inventory_a, inventory_b):
    paths = [tmp_path / "a.csv", tmp_path / "b.csv"]
    for path, inventory in zip(paths, [inventory_a, inventory_b]):
        path.write_text("episode_id,mode,severity\n" + "".join(
            f"{item}," + ("preserved,none\n" if item == "e-1" else "lost,severe\n")
            for item in inventory
        ), encoding="utf-8")
    with pytest.raises(ValueError, match="expected item inventory"):
        compare_annotations(*paths, expected_item_ids=["e-1", "e-2", "e-3"])


@pytest.mark.parametrize("expected", [[], ["e-1", "e-1"], [" e-1", "e-2"], ["e-1", True], "e-1", ["e-1", ""]])
def test_expected_double_coded_inventory_rejects_ambiguous_declarations(tmp_path, expected):
    path = tmp_path / "annotations.csv"
    path.write_text("episode_id,mode,severity\ne-1,preserved,none\ne-2,lost,severe\n", encoding="utf-8")
    with pytest.raises(ValueError, match="expected item inventory"):
        compare_annotations(path, path, expected_item_ids=expected)


def test_expected_inventory_can_use_the_frozen_duplicate_assignment(tmp_path):
    from label_plane.annotation_protocol import freeze_blinded_tasks

    _, selection = freeze_blinded_tasks([
        {"item_id": "épisode-1", "presented_text": "Keep the expiry condition."},
        {"item_id": "e-2", "presented_text": "Reject expired requests."},
    ], fraction=1, seed=0)
    a, b = tmp_path / "a.csv", tmp_path / "b.csv"
    a.write_text("episode_id,mode,severity\népisode-1,preserved,none\ne-2,lost,severe\n", encoding="utf-8")
    b.write_text("episode_id,mode,severity\ne-2,lost,severe\népisode-1,preserved,none\n", encoding="utf-8")
    legacy = compare_annotations(a, b)
    checked = compare_annotations(a, b, expected_item_ids=list(reversed(selection["duplicate_item_ids"])))
    assert checked["coverage"].pop("expected_item_inventory_checked") is True
    assert checked == legacy


def test_comparison_receipts_bind_raw_bytes_including_ignored_notes(tmp_path):
    import hashlib

    a, b = tmp_path / "a.csv", tmp_path / "b.csv"
    first = b"episode_id,mode,severity,notes\r\ne-1,preserved,none,first\r\ne-2,lost,severe,reviewed\r\n"
    second = first.replace(b"first", "café".encode("utf-8"))
    a.write_bytes(first)
    b.write_bytes(second)
    report = compare_annotations(a, b)
    assert report["mode_agreement"] == report["severity_agreement"] == 1.0
    assert report["input_sha256"] == {
        "a": hashlib.sha256(first).hexdigest(), "b": hashlib.sha256(second).hexdigest(),
    }
    assert compare_annotations(b, a)["input_sha256"] == {
        "a": hashlib.sha256(second).hexdigest(), "b": hashlib.sha256(first).hexdigest(),
    }


def test_changed_judgments_with_identical_statistics_have_distinct_receipts(tmp_path):
    a, b = tmp_path / "a.csv", tmp_path / "b.csv"
    original = "episode_id,mode,severity\ne-1,preserved,none\ne-2,lost,severe\n"
    changed = "episode_id,mode,severity\ne-1,lost,severe\ne-2,preserved,none\n"
    a.write_text(original, encoding="utf-8")
    b.write_text(changed, encoding="utf-8")
    before, after = compare_annotations(a, a), compare_annotations(b, b)
    assert {k: v for k, v in before.items() if k != "input_sha256"} == {
        k: v for k, v in after.items() if k != "input_sha256"
    }
    assert before["input_sha256"] != after["input_sha256"]


def test_receipts_keep_the_analyzed_snapshots_if_files_change_during_metrics(tmp_path, monkeypatch):
    import hashlib
    import protocol.irr as irr

    a, b = tmp_path / "a.csv", tmp_path / "b.csv"
    original = b"episode_id,mode,severity\ne-1,preserved,none\ne-2,lost,severe\n"
    a.write_bytes(original)
    b.write_bytes(original)
    agreement = irr.percent_agreement

    def replace_files(left, right):
        a.write_bytes(b"changed after analysis input was read")
        b.write_bytes(b"different replacement")
        return agreement(left, right)

    monkeypatch.setattr(irr, "percent_agreement", replace_files)
    report = irr.compare_annotations(a, b)
    assert report["mode_agreement"] == 1.0
    assert report["input_sha256"] == {"a": hashlib.sha256(original).hexdigest(), "b": hashlib.sha256(original).hexdigest()}
    assert a.read_bytes() != original and b.read_bytes() != original



@pytest.mark.parametrize("body", [
    'episode_id,mode,severity,notes\ne-1,preserved,none,"unfinished\ne-2,lost,severe,second\n',
    'episode_id,mode,severity,notes\ne-1,preserved,none,"note"trailing\ne-2,lost,severe,second\n',
    'episode_id,mode,severity,"notes\ne-1,preserved,none,first\ne-2,lost,severe,second\n',
])
@pytest.mark.parametrize("entry_point", ["load", "compare"])
def test_annotation_csv_rejects_malformed_quoted_records(tmp_path, body, entry_point):
    path = tmp_path / "malformed.csv"
    path.write_text(body, encoding="utf-8")
    with pytest.raises(ValueError, match="malformed annotation CSV"):
        if entry_point == "load":
            load_annotations(path)
        else:
            compare_annotations(path, path)


def test_annotation_csv_preserves_escaped_quotes_and_multiline_records(tmp_path):
    import csv
    import hashlib

    path = tmp_path / "quoted.csv"
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["episode_id", "mode", "severity", "notes"])
        writer.writerow(['épisode,"1"', "preserved", "none", 'quoted "judgment", and\nnewline'])
        writer.writerow(["e-2", "lost", "severe", ""])
    assert load_annotations(path) == [
        {"episode_id": 'épisode,"1"', "mode": "preserved", "severity": "none"},
        {"episode_id": "e-2", "mode": "lost", "severity": "severe"},
    ]
    report = compare_annotations(path, path, expected_item_ids=['épisode,"1"', "e-2"])
    assert report["n_items"] == 2
    assert report["mode_agreement"] == report["severity_agreement"] == 1.0
    assert report["input_sha256"] == dict.fromkeys(("a", "b"), hashlib.sha256(path.read_bytes()).hexdigest())
